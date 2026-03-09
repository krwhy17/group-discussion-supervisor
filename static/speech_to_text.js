// 假设你已经有一个录音按钮和一个用于显示文本结果的元素
let recordButton = document.getElementById('recordButton');
let resultDiv = document.getElementById('result');

recordButton.addEventListener('click', () => {
    // 实现录音功能
    // 这里你需要添加用于捕获音频的代码
    // ...

    // 录音完成后，发送数据到 Django 后端
    fetch('/speech-to-text/', {
        method: 'POST',
        body: audioData,  // audioData 是你录制的音频数据
        // 根据需要添加 headers 和其他配置
    })
    .then(response => response.json())
    .then(data => {
        resultDiv.innerText = data.transcript;  // 显示转换后的文本
    })
    .catch(error => {
        console.error('Error:', error);
    });
});
