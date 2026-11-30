function sendQuestion(){
        const result=document.getElementById("result");
        const question=document.getElementById("question");
        //<textarea> </textarea>는 태그가 열고 닫음에도 불구하고 value를 사용한다.

        if (question.value.trim() !==""){
            // alert("내용있음 삐릿-!");
        const body={"model": "k-exaone_v2.5",
        "messages": [{"role": "system",
        "content":"당신은 간결하고 정확하게 답변하는 기술 어시스턴트입니다. 답변시 한글로 답변"},
        {"role": "user","content": `${question.value.trim()} 100자 이내 답변`}],
        "max_tokens": 2048,"temperature": 0.7};

        // apikey = "sk-EjCR6mo_aJPe_zimS0vOw1stvWvtPluF5kDSl-kRC24";
        xhttp=new XMLHttpRequest();
        xhttp.open("post","http://127.0.0.1:3000/api/chat",true); 
        xhttp.setRequestHeader("Authorization", `Bearer ${apikey}`);
        xhttp.setRequestHeader("Content-Type", "application/json");
        xhttp.send(JSON.stringify(body));
        xhttp.onload=function(){
            obj=JSON.parse(xhttp.responseText); 
            result.innerText=obj.choices[0]["message"]["content"].trim();}

        }else{
            alert("내용없음 삐릿-!"); 
            question.focus();
            return;
        }
    }