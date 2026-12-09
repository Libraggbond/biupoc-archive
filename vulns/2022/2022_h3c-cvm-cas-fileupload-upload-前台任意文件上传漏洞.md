---
title: H3C CVM /cas/fileUpload/upload 前台任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: H3C CVM
published: '2022-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZbS9h7Q1JZ0jD9heYqig3mc2PTfCkGzzS7LtzTuMsNZBRYVmVmmbZnT8A_AH-gsgzDf8P1Q-FXZ327b51Rabi4LD-6fG4dH6M7kwpNNcnvaLLpLXeg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/H3C/H3C-CVM-upload%E6%8E%A5%E5%8F%A3%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.md
- https://www.tutusec.com/788.html
- https://www.aqtd.com/nd.jsp?id=7779
- https://bbs.decoyit.com/thread-221-1-1.html
- https://cn-sec.com/archives/3388132.html
- https://github.com/MY0723/2022-Hvv-POC/blob/main/H3C%20CVM%20%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://x.threatbook.com/v5/article?threatInfoID=108878
- https://www.nm.edu.cn/info/1024/1191.htm
- https://ddpoc.com/DVB-2024-8045.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/h3c-cvm-arbitrary-file-upload.yaml
- https://cn-sec.com/archives/3819011.html
- https://cn-sec.com/archives/2733742.html
- https://cn-sec.com/archives/3195601.html
---

# H3C CVM /cas/fileUpload/upload 前台任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZbS9h7Q1JZ0jD9heYqig3mc2PTfCkGzzS7LtzTuMsNZBRYVmVmmbZnT8A_AH-gsgzDf8P1Q-FXZ327b51Rabi4LD-6fG4dH6M7kwpNNcnvaLLpLXeg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：H3C CVM
- **收录日期**：2022-09-02
- **PoC 状态**：Not yet public

## 描述

H3C CVM /cas/fileUpload/upload 路径存在任意文件上传漏洞，攻击者可以上传任意文件，获取 webshell，控制服务器权限，读取敏感信息等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/H3C/H3C-CVM-upload%E6%8E%A5%E5%8F%A3%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.md
- https://www.tutusec.com/788.html
- https://www.aqtd.com/nd.jsp?id=7779
- https://bbs.decoyit.com/thread-221-1-1.html
- https://cn-sec.com/archives/3388132.html
- https://github.com/MY0723/2022-Hvv-POC/blob/main/H3C%20CVM%20%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://x.threatbook.com/v5/article?threatInfoID=108878
- https://www.nm.edu.cn/info/1024/1191.htm
- https://ddpoc.com/DVB-2024-8045.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/h3c-cvm-arbitrary-file-upload.yaml
- https://cn-sec.com/archives/3819011.html
- https://cn-sec.com/archives/2733742.html
- https://cn-sec.com/archives/3195601.html
