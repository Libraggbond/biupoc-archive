---
title: 灵当CRM uploadRecordFile.php 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 灵当
product: 灵当CRM
published: '2024-12-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FPZLhRjPFT2-sopZuczHXm8JNNys16FUUW3TCuXPVuVQhhApcH6YlIOj_dtiPiGz9yZ8gnyPvPBZR6xHGPILyvZRvUycyu5J35lj4JfCSgnslg
references:
- https://mrxn.net/jswz/51mis-upload-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uploadfile%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/51mis-uploaddify-uploadify-rce.html
- https://www.secevery.com/toBugInfo?id=1864624481761017857
- https://cn-sec.com/archives/3214002.html
- https://wiki.shikangsi.com/post/share/8c9422c2-ecad-4471-97a2-6f8035a2ddf5
- https://cn-sec.com/archives/3409586.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3wechatSession%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
---

# 灵当CRM uploadRecordFile.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FPZLhRjPFT2-sopZuczHXm8JNNys16FUUW3TCuXPVuVQhhApcH6YlIOj_dtiPiGz9yZ8gnyPvPBZR6xHGPILyvZRvUycyu5J35lj4JfCSgnslg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：灵当CRM
- **收录日期**：2024-12-24
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/51mis-upload-rce.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uploadfile%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/51mis-uploaddify-uploadify-rce.html
- https://www.secevery.com/toBugInfo?id=1864624481761017857
- https://cn-sec.com/archives/3214002.html
- https://wiki.shikangsi.com/post/share/8c9422c2-ecad-4471-97a2-6f8035a2ddf5
- https://cn-sec.com/archives/3409586.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%81%B5%E5%BD%93CRM/%E7%81%B5%E5%BD%93CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3wechatSession%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
