(function(){
  var b=document.querySelector('.nav-toggle'),n=document.getElementById('site-nav');
  if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('is-open');b.setAttribute('aria-expanded',o?'true':'false');});}
  var y=document.getElementById('year');if(y){y.textContent=new Date().getFullYear();}
})();
