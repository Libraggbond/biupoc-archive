---
title: 灵当 CRM /crm/uploaddify/uploadify.php 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 灵当
product: 灵当CRM
published: '2024-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jYjgO0EMWklIK9k9AfMsZJaMen_DyJyAHmY-Bqt1NTt-BZUDSEDPqquMjY5gNeaH1e9-NElqajxdB8B9nhGKMKB-XpNqcCfIlxos5bjP2w
references:
- https://mrxn.net/jswz/51mis-uploaddify-uploadify-rce.html
- https://www.secevery.com/toBugInfo?id=1864624481761017857
- https://mrxn.net/jswz/51mis-upload-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uploadfile%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3214002.html
- https://mrxn.net/record/202502
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 灵当 CRM /crm/uploaddify/uploadify.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jYjgO0EMWklIK9k9AfMsZJaMen_DyJyAHmY-Bqt1NTt-BZUDSEDPqquMjY5gNeaH1e9-NElqajxdB8B9nhGKMKB-XpNqcCfIlxos5bjP2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：灵当CRM
- **收录日期**：2024-12-13
- **PoC 状态**：Not yet public

## 描述

灵当 CRM /crm/uploaddify/uploadify.php存在文件上传漏洞，文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/51mis-uploaddify-uploadify-rce.html
- https://www.secevery.com/toBugInfo?id=1864624481761017857
- https://mrxn.net/jswz/51mis-upload-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uploadfile%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3214002.html
- https://mrxn.net/record/202502
- https://github.com/Mr-xn/Penetration_Testing_POC
