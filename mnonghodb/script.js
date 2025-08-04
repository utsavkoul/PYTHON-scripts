"use strict";
var id=document.getElementById("name");
var uname=document.getElementById("field");
var credentials={
    id:uname,
}
function storecredentials(id,uname){
    credentials['id']=id;
    credentials['uname']=uname;
    console.log(credentials)
}
console.log("id");

var id=prompt();
var uname=prompt();

var printlog= storecredentials(id,uname)
console.log(printlog)