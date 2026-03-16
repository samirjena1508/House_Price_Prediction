document.getElementById("predictForm").addEventListener("submit",function(e){

e.preventDefault();

let formData = new FormData(this);

let result = document.getElementById("result");

result.innerText="Calculating price...";

fetch("/predict",{
method:"POST",
body:formData
})
.then(res=>res.json())
.then(data=>{

result.innerText="Estimated Price: ₹ "+data.price+" Lakhs";

})
.catch(err=>{

result.innerText="Prediction failed";

});

});