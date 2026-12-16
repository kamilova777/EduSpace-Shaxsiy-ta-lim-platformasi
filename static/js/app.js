const menuButton=document.getElementById("menuButton");
if(menuButton)menuButton.addEventListener("click",()=>document.getElementById("sidebar").classList.toggle("open"));
const themeButton=document.getElementById("themeButton");
if(localStorage.getItem("eduspace-theme")==="dark")document.body.classList.add("dark-mode");
if(themeButton)themeButton.addEventListener("click",()=>{document.body.classList.toggle("dark-mode");localStorage.setItem("eduspace-theme",document.body.classList.contains("dark-mode")?"dark":"light");});
