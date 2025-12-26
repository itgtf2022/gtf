if ('serviceWorker' in navigator) {
  navigator.serviceWorker.register('/static/app/js/sw-agr.js')
    .then(registration => {
      console.log('Service Worker registered with scope:', registration.scope);
    })
    .catch(error => {
      console.error('Service Worker registration failed:', error);
    });
}

let qrScanner;
var arrayResult = [];
var badResult = [];
const resultLbl = document.querySelector("result");
// const startButton = document.getElementById('startButton');
// const textButton = document.getElementById('textButton');
const resetButton = document.getElementById('resetButton');
// const importButton = document.getElementById('importButton');
// const fileInput = document.getElementById('fileInput');
const exportButton = document.getElementById('exportButton');
const infoTopLbl = document.getElementById('infoTopLbl');
const counterLbl = document.getElementById('counter');
//const circle = document.querySelector('circle');
const inpCode = document.getElementById('input-code');
const video = document.querySelector('video');
const inpBlock = document.getElementById('div-inp');
const reader = document.getElementById('reader');
const scanBlock = document.getElementById('scanner');
const sourceSelect = document.getElementById('sourceSelect');
const dateCreate = document.getElementById('dateCreate');
const dateCreateWrap = document.getElementById('date-create-wrapper');
const tastesLbl = document.querySelector('tastes');
const nameTastes = document.getElementById('nameTastes');
const saveButton = document.getElementById('saveButton');
const shareButton = document.getElementById('shareButton');
const clearInput = document.getElementById('clearInput');

var html5QrCode,html5QrcodeScanner;

let good = new Audio("/static/app/audio/good.mp3");
let alarm = new Audio("/static/app/audio/alarm.mp3");
let beep = new Audio("/static/app/audio/beep.mp3");
let counter = 0;
let selectedDeviceId;
let oldResult = null;
let cameraId = null;
let tastes = "";
var lastDateCreate = "";

let agrKey = null;
let maskKey = /^00+\d{18}$/ms;
let maskCode = /^01+\d{17}.{12}91EE1192.{44}$/ms;
const confGlob = {"countAgrKey":20,"countCode":83};

let qrboxFunction = function(viewfinderWidth, viewfinderHeight) {
    let minEdgePercentage = 0.7; // 70%
    let minEdgeSize = Math.min(viewfinderWidth, viewfinderHeight);
    let qrboxSize = Math.floor(minEdgeSize * minEdgePercentage);
    return {
        width: qrboxSize,
        height: qrboxSize
    };
}

const arrTastes = { 4620180550384:"А4 Банан 80гр",
					4620180550360:"А4 Шашлык Барбекю 80гр",
					4620180550353:"А4 Пломбир 80гр",
					4620180550322:"А4 Сыр Чеддер 80гр",
					4620180550346:"А4 Сметана и Лук 80гр",
					4620180550339:"А4 Краб 80гр",
					4620180550278:"А4 Краб 50гр",
					4620180550292:"А4 Сыр Чеддер 50гр",
					4620180550285:"А4 Сметана и Лук 50гр",
					4620180550407:"ВВ Сметана с укропом 80гр",
					4620180550421:"ВВ Сыр и Перец 80гр",
					4620180550445:"ВВ Сыр, Томат и Травы 80гр",
					4620180550391:"ВВ Креветка 80гр",
					4620180550506:"КЛ Сыр Чеддер 80гр",
					4620180550544:"КЛ Сметана с укропом 80гр",
					4620180550469:"КЛ Краб 80гр",
					4620180550605:"КЛ Креветка 80гр",
					4620180550483:"КЛ Сметана и лук 80гр",
					4620180550520:"КЛ Паприка 80гр",
					4620180550582:"КЛ Сыр, томат и травы 80гр",
					4620180550568:"КЛ Сыр и перец 80гр",
					4620180550209:"ХЛ Сыр Чеддер 50гр",
					4620180550186:"ХЛ Сметана и лук 50гр",
					4620180551428:"ОЗОН Сыр Чеддер",
					4620180551466:"ОЗОН Сметана и лук",
					4620180551527:"ОЗОН Паприка",
					4620180551534:"ОЗОН Краб",
					}

let conf = { fps: 30,videoConstraints: {
				facingMode: 'environment',
				width: 1980,
			},
			qrbox: {width: 150, height: 150},
			showTorchButtonIfSupported: true,
			supportedScanTypes: [Html5QrcodeScanType.SCAN_TYPE_CAMERA],
			formatsToSupport: [ Html5QrcodeSupportedFormats.DATA_MATRIX],
			rememberLastUsedCamera: false,
			showZoomSliderIfSupported: true,
			defaultZoomValueIfSupported: 1,
			};

window.addEventListener('load', function () {
	inpCode.focus();
      clearInput.addEventListener('click',function(){
		  inpCode.value="";
	  });
	  inpCode.addEventListener('input',function(){
		let val = this.value;
		if(agrKey && val.length >= confGlob["countCode"]){
			if(maskCode.test(val)){
				addCheck(val);
				
			}else{
				infoTopLbl.textContent="Требуется код маркировки";
				alarm.play();
			}
			this.value = "";
			this.focus();
		}else if(!agrKey && val.length >= confGlob["countAgrKey"]){
			if(maskKey.test(val)){
				agrKey = val;
				good.play();
				//circle.setAttribute("fill", "green");
				infoTopLbl.textContent="Наберите упаковку";
			}else{
				infoTopLbl.textContent="Требуется код упаковки";
				alarm.play();
			}
			this.value = "";
			this.focus();
		}
	  });

	resetButton.addEventListener('click', () => {
			if(!confirm("Точно остановить и сбросить все значения?")){return}
			$(inpBlock).removeClass('hidden');
			$(reader).addClass('hidden');
			oldResult=null;
			resultLbl.textContent = '';
			counterLbl.textContent = "0";
			tastesLbl.textContent = "";
			badResult=[];
			arrayResult=[];
			counter = 0;
			inpCode.value = "";
		    $(".shared-show").removeClass("hidden");
			//circle.setAttribute("fill", "grey");
			inpCode.focus();
			$(inpBlock).addClass("grey").removeClass("red").removeClass("green");
			infoTopLbl.textContent="Введите код упаковки";
			agrKey = null;
			if(html5QrcodeScanner){
              html5QrcodeScanner.clear();
            }
	})
	exportButton.addEventListener('click', () => {
		if(arrayResult.length == 0){alert("Нет значений для экспорта");return}
		exportToCsv();
	});
	$("#result,#info,#scanner").on("click",function(){
		inpCode.focus();
	});
	$("#clipboard").on("click",function(){
		if(resultLbl.textContent.length > 0){
			navigator.clipboard.writeText(resultLbl.textContent);
		}
	});
	$(document).on("click","#reader__header_message",function(){
		this.style.display="none";
	});
	$(".shared-show").on("click",function(){
		$("#shared").addClass("share-show-block");
		
	});
	$(".close-shared ").on("click",function(){
		$("#shared").removeClass("share-show-block");
		
	});
	$("#backButton").on("click",function(){
		$("#date-create-wrapper").addClass("hidden");
	});
	  saveButton.addEventListener("click",function(){
		if(lastDateCreate=="" || nameTastes.value == ""){alert("Заполните все поля");return}
		let csvString = arrayResult.join('\r\n');
		const encodedUri = 'data:text/csv;charset=utf-8,' + encodeURIComponent(csvString);
		let dc = lastDateCreate.split("-");
		let filename = nameTastes.value.replaceAll(" ","_")+"_"+dc[2]+"_"+dc[1]+"_"+dc[0]+".csv";
		const link = document.createElement('a');
		link.setAttribute('href', encodedUri);
		link.setAttribute('download', filename);
		document.body.appendChild(link);
		link.click();
		document.body.removeChild(link);
		dateCreateWrap.classList.add("hidden");
	  });
	  shareButton.addEventListener("click", async function(){
		if(lastDateCreate=="" || nameTastes.value == ""){alert("Заполните все поля");return}
		let csvString = arrayResult.join('\n');
		let dc = lastDateCreate.split("-");
		let filename = nameTastes.value.replaceAll(" ","_")+"_"+dc[2]+"_"+dc[1]+"_"+dc[0]+".csv";
		let file = new File([csvString],filename,{type:"text/csv"});
		const shareData = {
			files: [file],
			title: 'Агрегированные КМ',
			text: `${agrKey} ${counter} кодов`,
		};
		
		if (navigator.canShare(shareData)) {
			try {
				await navigator.share(shareData);
			} catch (error) {
				console.error('Error sharing file:', error);
			}
		} else {
			alert('Отправка файлов не доступна на этом устройстве');
		}
		dateCreateWrap.classList.add("hidden");
	  });
	dateCreate.addEventListener("input",function(){
		lastDateCreate=this.value;
	});
});

function isNumeric(str) {
  if (typeof str != "string") return false // we only process strings!  
  return !isNaN(str) && // use type coercion to parse the _entirety_ of the string (`parseFloat` alone does not do this)...
         !isNaN(parseFloat(str)) // ...and ensure strings of whitespace fail
}
function exportToCsv(filename = 'ChestniyZnak.csv') {
	dateCreateWrap.classList.remove("hidden");
	let name = (arrTastes[tastes] === "undefined") ? filename : arrTastes[tastes];
	nameTastes.value = name;
	dateCreate.value = lastDateCreate;
}
function addCheck(val){
	if(oldResult != val+"\t"+agrKey){
		oldResult = val+"\t"+agrKey;
		if(arrayResult.includes(val+"\t"+agrKey)){
			alarm.play();
			if(!badResult.includes(val+"\t"+agrKey)){badResult.push(val+"\t"+agrKey)};
			//circle.setAttribute("fill", "red");
			infoTopLbl.textContent="Повтор кода маркировки";
			$(inpBlock).addClass("red").removeClass("grey").removeClass("green");
		}else{
			arrayResult.push(val+"\t"+agrKey);
			counter+=1;
			counterLbl.textContent = counter;
			good.play();
			//circle.setAttribute("fill", "green");
			infoTopLbl.textContent="Наберите упаковку";
			$(inpBlock).addClass("green").removeClass("grey").removeClass("red");
		}
	}else{
		//circle.setAttribute("fill", "gray");
		$(inpBlock).addClass("grey").removeClass("red").removeClass("green");
	}
    resultLbl.textContent = val;
	tastes = val.slice(3,16);
	//console.log(tastes,arrTastes[tastes])
	tastesLbl.textContent = arrTastes[tastes] === "undefined" ? "..." : arrTastes[tastes];
		//let arr = val.split(val[32]);
		//let bs64 = atob(arr.pop());
		//console.log(arr,bs64);
}
function check(val){
	if(val.length==0){return}
	if(val.charCodeAt(0)==29){
		val=val.substring(1);
		addCheck(val);
	}else{
		console.log(val.length);
		resultLbl.textContent = "Это не маркировка Честного знака";
		tastesLbl.textContent = "";
		alarm.play();
		//circle.setAttribute("fill", "red");
		$(inpBlock).addClass("red").removeClass("grey").removeClass("green");
	}
}
function base64ToFile(base64String, filename, mimeType) {
  const byteCharacters = atob(base64String);
  const byteNumbers = new Array(byteCharacters.length);
  for (let i = 0; i < byteCharacters.length; i++) {
    byteNumbers[i] = byteCharacters.charCodeAt(i);
  }
  const byteArray = new Uint8Array(byteNumbers);
  const blob = new Blob([byteArray], { type: mimeType });
  return new File([blob], filename, { type: mimeType });
}
function onCameras() {
	Html5Qrcode.getCameras().then(devices => {
	  /**
	   * devices would be an array of objects of type:
	   * { id: "id", label: "label" }
	   */
	  if (devices && devices.length) {
		cameraId = devices[0].id;
		let selecBlock = document.getElementById("sourceSelectPanel");
		selecBlock.style.display = "block";
		devices.forEach((element) => {
	  const sourceOption = document.createElement('option');
	  sourceOption.text = element.label;
	  sourceOption.value = element.id;
	  sourceSelect.appendChild(sourceOption);
	  });
		sourceSelect.onchange = () => {
		cameraId = sourceSelect.value;
		};

	  }
	  
	}).catch(err => {
		resultLbl.textContent = err;
	});
	
}
function onScanSuccess(decodedText, decodedResult) {
  // handle the scanned code as you like, for example:
  check(decodedText);
  //console.log(`Code matched = ${decodedText}`, decodedResult);
}