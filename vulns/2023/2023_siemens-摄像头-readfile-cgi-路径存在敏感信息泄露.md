---
title: SIEMENS 摄像头 /readfile.cgi 路径存在敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: SIEMENS
published: '2023-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KFkIOxMKhRBcflFD3dXp4EJYq0BkQU5dhRCHpMQywZUPHJr_K-dhyDJzFnQGMWE7AiWByb-RThdxcVG0yt2LSL47jfVa2YWYzmfpUCLgUuT1aRtCvjdbS-w
references:
- https://www.ddpoc.com/DVB-2021-558.html
- https://www.exploit-db.com/exploits/40254
- https://www.rapid7.com/db/modules/auxiliary/gather/ipcamera_password_disclosure/
- https://github.com/rapid7/metasploit-framework/blob/master/documentation/modules/auxiliary/gather/ipcamera_password_disclosure.md
---

# SIEMENS 摄像头 /readfile.cgi 路径存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KFkIOxMKhRBcflFD3dXp4EJYq0BkQU5dhRCHpMQywZUPHJr_K-dhyDJzFnQGMWE7AiWByb-RThdxcVG0yt2LSL47jfVa2YWYzmfpUCLgUuT1aRtCvjdbS-w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：SIEMENS
- **收录日期**：2023-03-22
- **PoC 状态**：Not yet public

## 描述

SIEMENS摄像头(CVMS2025-IR + CCMS2025)允许未经认证的用户通过浏览器发出的简单请求远程获取用户名和密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-558.html
- https://www.exploit-db.com/exploits/40254
- https://www.rapid7.com/db/modules/auxiliary/gather/ipcamera_password_disclosure/
- https://github.com/rapid7/metasploit-framework/blob/master/documentation/modules/auxiliary/gather/ipcamera_password_disclosure.md
