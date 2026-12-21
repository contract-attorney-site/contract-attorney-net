(function(){
  document.documentElement.classList.add('js');
  var b=document.querySelector('.nav-toggle'),n=document.getElementById('site-nav');
  if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('is-open');b.setAttribute('aria-expanded',o?'true':'false');});}
  var y=document.getElementById('year');if(y){y.textContent=new Date().getFullYear();}
  var secs=document.querySelectorAll('article section, .cards, .trust');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px'});
    secs.forEach(function(s){s.classList.add('reveal');io.observe(s);});
  }
})();
