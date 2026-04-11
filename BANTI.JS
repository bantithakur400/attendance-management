1
function markPresent(btn){
 if(confirm("Present mark karna hai?")){ 
    let td = btn.parentElement;
     td.innerHTML = '<button style="background:green;color:white;border:none;padding:6px 12px;">Present</button>';
      } } 
      function markAbsent(btn){
       if(confirm("Absent mark karna hai?")){
         let td = btn.parentElement; 
         td.innerHTML = '<button style="background:red;color:white;border:none;padding:6px 12px;">Absent</button>'; } } 