// Newsletter signup and unsubscribe forms. The API lives at /api/* (Cloudflare Worker, see worker/newsletter.js).
// Messages follow the page language (<html lang>): en, fr or de.
(function(){
  var M={
    en:{invalid:'Enter a valid email address.',sending:'Sending…',soon:'Signup opens soon. Please try again later.',error:'Something went wrong. Please try again later.',ok:"Thanks. You're on the list.",un:'Done. This address will not receive the newsletter anymore.'},
    fr:{invalid:'Saisissez une adresse e-mail valide.',sending:'Envoi…',soon:"Les inscriptions ouvrent bientôt. Réessayez plus tard.",error:"Une erreur s'est produite. Réessayez plus tard.",ok:'Merci. Vous êtes sur la liste.',un:"C'est fait. Cette adresse ne recevra plus la newsletter."},
    de:{invalid:'Bitte geben Sie eine gültige E-Mail-Adresse ein.',sending:'Wird gesendet…',soon:'Die Anmeldung öffnet bald. Bitte versuchen Sie es später noch einmal.',error:'Etwas ist schiefgelaufen. Bitte versuchen Sie es später noch einmal.',ok:'Danke. Sie sind auf der Liste.',un:'Erledigt. Diese Adresse erhält den Newsletter nicht mehr.'}
  };
  var L=M[(document.documentElement.lang||'en').slice(0,2)]||M.en;
  var EMAIL=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function wire(form, path, ok){
    if(!form)return;
    var t0=Date.now(), msg=form.querySelector('.nl-msg'), btn=form.querySelector('button[type=submit]'), input=form.querySelector('input[type=email]'), hp=form.querySelector('.hp');
    form.addEventListener('submit',function(e){
      e.preventDefault();
      var email=input.value.trim();
      if(!EMAIL.test(email)){msg.textContent=L.invalid;input.focus();return;}
      btn.disabled=true; msg.textContent=L.sending;
      fetch(path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:email,website:hp?hp.value:'',t:Date.now()-t0})})
        .then(function(r){return r.json().catch(function(){return {ok:false,error:L.soon}})})
        .then(function(d){
          if(d&&d.ok){msg.textContent=ok;form.reset();}
          else{msg.textContent=(d&&d.error&&(L===M.en||d.error===L.soon))?d.error:L.error;}
        })
        .catch(function(){msg.textContent=L.error;})
        .then(function(){btn.disabled=false;});
    });
  }
  wire(document.getElementById('nl-form'),'/api/subscribe',L.ok);
  wire(document.getElementById('un-form'),'/api/unsubscribe',L.un);
})();
