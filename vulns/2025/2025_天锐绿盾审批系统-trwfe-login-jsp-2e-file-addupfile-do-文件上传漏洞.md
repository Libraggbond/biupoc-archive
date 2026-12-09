---
title: 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/file/addUpFile.do 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ir4q3Q5o-VMqBhW57fxQ7XNdz6u8vkbZtIkh7Q3BAq0hOTsNRrobe_TlTjsUnRhdG5V6zmVe31xZczvuuCaNcKgdUbBxuxdRT-KbYCgs8c2PPdE7q5a1hFdG-salzwLD4GReYEsUvW4uNJ7nwUc
references:
- https://mrxn.net/jswz/trwfe-addUpFile-upload-rce.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
- https://cn-sec.com/archives/3127703.html
- https://www.ddpoc.com/DVB-2023-5564.html
- https://cn-sec.com/archives/4936606.html
---

# 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/file/addUpFile.do 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ir4q3Q5o-VMqBhW57fxQ7XNdz6u8vkbZtIkh7Q3BAq0hOTsNRrobe_TlTjsUnRhdG5V6zmVe31xZczvuuCaNcKgdUbBxuxdRT-KbYCgs8c2PPdE7q5a1hFdG-salzwLD4GReYEsUvW4uNJ7nwUc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统接口（/trwfe/login.jsp/.%2e/file/addUpFile.do）存在文件上传漏洞。攻击者可通过构造恶意请求，绕过系统安全限制，将危险文件（如Webshell）非法上传至服务器。该漏洞通常由于对上传文件的类型、内容或路径校验不严导致，可能直接影响系统机密性和完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-addUpFile-upload-rce.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
- https://cn-sec.com/archives/3127703.html
- https://www.ddpoc.com/DVB-2023-5564.html
- https://cn-sec.com/archives/4936606.html
