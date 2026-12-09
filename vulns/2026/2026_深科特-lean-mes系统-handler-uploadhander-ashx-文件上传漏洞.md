---
title: 深科特 LEAN MES系统 /Handler/UploadHander.ashx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 深科特
product: 深科特LEAN MES系统
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A9EWbMPdW5qqypWA-CzdqxFEGWyd_mvrXk2gvZn6ogcGrBJeywJLYx4sYibqLXax-1kOkOoL9Jlmu4RB9s45ajHMQVmILyx07rZTKf4MeXVcmIR0HU0yrr1PgukCxsU
references:
- https://mrxn.net/jswz/lean-mes-UploadHander-fileuplaod-rce.html
- https://www.ddpoc.com/DVB-2026-11035.html
- http://cn-sec.com/archives/5138488.html
- https://www.gm7.org/archives/64010
- https://security.zone.ci/secarticles/wx/515652.html
- https://www.gm7.org/archives/77663
- https://cn-sec.com/archives/5155914.html
---

# 深科特 LEAN MES系统 /Handler/UploadHander.ashx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A9EWbMPdW5qqypWA-CzdqxFEGWyd_mvrXk2gvZn6ogcGrBJeywJLYx4sYibqLXax-1kOkOoL9Jlmu4RB9s45ajHMQVmILyx07rZTKf4MeXVcmIR0HU0yrr1PgukCxsU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：深科特LEAN MES系统
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

LEAN MES系统是由深圳市深科特信息技术有限公司开发的一款应用系统，主要用于生产调度、产品跟踪、质量控制等车间管理功能。LEAN MES精益制造执行系统通过强调制造过程的信息化和透明化，帮助企业由粗放式向精益化管理模式升级。该系统/Handler/UploadHander.ashx存在任意文件上传漏洞。攻击者可通过构造恶意请求，绕过文件类型或内容校验，上传恶意文件（如WebShell），实现任意命令执行，获取服务器控制权限，导致敏感数据泄露或系统被进一步攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/lean-mes-UploadHander-fileuplaod-rce.html
- https://www.ddpoc.com/DVB-2026-11035.html
- http://cn-sec.com/archives/5138488.html
- https://www.gm7.org/archives/64010
- https://security.zone.ci/secarticles/wx/515652.html
- https://www.gm7.org/archives/77663
- https://cn-sec.com/archives/5155914.html
