---
title: 深科特 LEAN MES系统 /Handler/UploadPortraits.ashx 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 深科特
product: 深科特LEAN MES系统
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-Q_P3ryoRxkuIY4MTKlJGK8qzEUIoFK8op2AeNBRDY67QJRhM3ziQrOST5rpDF2mYXgEaE_tswKQIytMYXTxe2jMv9cwXoW9fszeti2Lc_0n9C9RWymt0d2NFE-qYF812jIleA
references:
- https://mrxn.net/jswz/lean-mes-UploadPortraits-fileupload-rce.html
- https://mrxn.net/jswz/lean-mes-UploadHander-fileuplaod-rce.html
- http://cn-sec.com/archives/tag/ashx
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0
- https://www.ddpoc.com/DVB-2026-11035.html
- https://cn-sec.com/archives/3603427.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
---

# 深科特 LEAN MES系统 /Handler/UploadPortraits.ashx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-Q_P3ryoRxkuIY4MTKlJGK8qzEUIoFK8op2AeNBRDY67QJRhM3ziQrOST5rpDF2mYXgEaE_tswKQIytMYXTxe2jMv9cwXoW9fszeti2Lc_0n9C9RWymt0d2NFE-qYF812jIleA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：深科特LEAN MES系统
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

深科特 LEAN MES 精益制造执行系统存在 UploadPortraits.ashx 文件上传漏洞，因系统后台 UploadPortraits.cs 未对上传文件的后缀名做任何校验，攻击者可构造恶意请求直接上传.aspx 等恶意脚本文件至服务器可访问目录，进而实现远程代码执行（RCE），完全控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/lean-mes-UploadPortraits-fileupload-rce.html
- https://mrxn.net/jswz/lean-mes-UploadHander-fileuplaod-rce.html
- http://cn-sec.com/archives/tag/ashx
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0
- https://www.ddpoc.com/DVB-2026-11035.html
- https://cn-sec.com/archives/3603427.html
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
