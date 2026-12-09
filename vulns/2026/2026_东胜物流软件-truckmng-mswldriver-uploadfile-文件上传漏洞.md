---
title: 东胜物流软件 /TruckMng/MsWlDriver/UploadFile 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 东胜
product: 东胜物流软件
published: '2026-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Hh9Mi467FEZdZLIGOBtP-rzP6XQ3bYhj4NOXGNBWHGZkLvNHdoCONcgXvYy4go1e70aqvtiPiNjxUZtqPEad-SvaPMA4FHaZUte_8eBX34VSH7_UYgyAMucw8FA7G5wY
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6CertUpload%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7474.html
- https://github.com/kk12-30/2025hvv
- https://www.ihonker.com/thread-33364-1-1.html
- https://www.secevery.com/toBugInfo?id=1858456344556519425
- https://ddpoc.com/DVB-2024-8470.html
- https://cn-sec.com/archives/4930856.html
- https://mrxn.net/jswz/dongsheng-SoftMng-FileInputHandler-Upload-RCE.html
- https://mrxn.net/jswz/dongsheng-CommMng-Print-UploadMailFile-RCE.html
- https://github.com/Nriver/wy876-POC
---

# 东胜物流软件 /TruckMng/MsWlDriver/UploadFile 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Hh9Mi467FEZdZLIGOBtP-rzP6XQ3bYhj4NOXGNBWHGZkLvNHdoCONcgXvYy4go1e70aqvtiPiNjxUZtqPEad-SvaPMA4FHaZUte_8eBX34VSH7_UYgyAMucw8FA7G5wY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：东胜物流软件
- **收录日期**：2026-01-05
- **PoC 状态**：Not yet public

## 描述

东胜物流软件系统中，/TruckMng/MsWlDriver/UploadFile 接口存在文件上传漏洞，该接口在处理用户上传文件时缺乏有效的类型校验和安全限制，攻击者可构造恶意请求上传任意文件，从而在服务器上执行恶意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6CertUpload%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7474.html
- https://github.com/kk12-30/2025hvv
- https://www.ihonker.com/thread-33364-1-1.html
- https://www.secevery.com/toBugInfo?id=1858456344556519425
- https://ddpoc.com/DVB-2024-8470.html
- https://cn-sec.com/archives/4930856.html
- https://mrxn.net/jswz/dongsheng-SoftMng-FileInputHandler-Upload-RCE.html
- https://mrxn.net/jswz/dongsheng-CommMng-Print-UploadMailFile-RCE.html
- https://github.com/Nriver/wy876-POC
