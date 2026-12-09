---
title: 百卓PatrolFlow多业务安全网关 /user/exempttff.php 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: 百卓PatrolFlow
published: '2025-01-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6qYdM8zIuh57iPoMImYVXEViK5YtCw3NYie9z6sS47afKjZbPEGMuBrkct0wost9Yl8Vco7fWlTV1btbsCYO7wqOpe5NTRZE8Yt7iFd0xyG-1I9UYfc3oH0lDzi2nhVU-3vEnjlByAQo3K7ZTQ
references:
- https://www.secevery.com/toBugInfo?id=1858765884833447937
- https://mrxn.net/jswz/baizhuosmart-uploadfile-rce.html
- https://github.com/Threekiii/Awesome-POC/blob/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E7%99%BE%E5%8D%93%20Patflow%20showuser.php%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Awesome-POC/tree/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E
- https://www.secevery.com/search?keyword=%E7%99%BE%E5%8D%93PatrolFlow
---

# 百卓PatrolFlow多业务安全网关 /user/exempttff.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6qYdM8zIuh57iPoMImYVXEViK5YtCw3NYie9z6sS47afKjZbPEGMuBrkct0wost9Yl8Vco7fWlTV1btbsCYO7wqOpe5NTRZE8Yt7iFd0xyG-1I9UYfc3oH0lDzi2nhVU-3vEnjlByAQo3K7ZTQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：百卓PatrolFlow
- **收录日期**：2025-01-22
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1858765884833447937
- https://mrxn.net/jswz/baizhuosmart-uploadfile-rce.html
- https://github.com/Threekiii/Awesome-POC/blob/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E7%99%BE%E5%8D%93%20Patflow%20showuser.php%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Awesome-POC/tree/master/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E
- https://www.secevery.com/search?keyword=%E7%99%BE%E5%8D%93PatrolFlow
