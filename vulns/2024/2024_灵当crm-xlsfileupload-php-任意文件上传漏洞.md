---
title: 灵当CRM XlsFileUpload.php 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 灵当
product: 灵当CRM
published: '2024-12-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QiA5hfn1y1yt2iilVeYIJbwBg3UX3Pb9TbSgZ9FAOP3mnAaJux7AS1-TykqA7EjHQekdSEZEEDw1sjR0sJHhv-tE0eXYVpuPIuQ2A8A5sg
references:
- https://www.gm7.org/archives/20898
- https://ddpoc.com/DVB-2025-9523.html
- https://zone.ci/secarticles/wx/476846.html
- https://cn-sec.com/archives/4820954.html
- https://nosec.org/m/share/5893.html
- https://cn-sec.com/archives/tag/xlsfileupload-php
---

# 灵当CRM XlsFileUpload.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QiA5hfn1y1yt2iilVeYIJbwBg3UX3Pb9TbSgZ9FAOP3mnAaJux7AS1-TykqA7EjHQekdSEZEEDw1sjR0sJHhv-tE0eXYVpuPIuQ2A8A5sg) ｜ 归档时间：2026-12-09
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

- https://www.gm7.org/archives/20898
- https://ddpoc.com/DVB-2025-9523.html
- https://zone.ci/secarticles/wx/476846.html
- https://cn-sec.com/archives/4820954.html
- https://nosec.org/m/share/5893.html
- https://cn-sec.com/archives/tag/xlsfileupload-php
