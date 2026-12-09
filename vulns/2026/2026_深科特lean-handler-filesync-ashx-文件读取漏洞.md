---
title: 深科特LEAN /Handler/FileSync.ashx 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 深科特
product: 深科特LEAN
published: '2026-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3npRUrazI2s8BWj6lUqbvDVGfxQYeFuLbNaD4QDjY2dRBFoRjkWPsgxUDyC2dkMiz-t4eCk3LW5sshqwLR0WA3AiHXjLnw0hIuIu4y5Di0pswA
references:
- https://mrxn.net/jswz/lean-mes-FileSync-fileupload-rce-ssrf-filerad.html
- http://cn-sec.com/archives/5130743.html
- https://www.gm7.org/archives/59836
- https://security.zone.ci/secarticles/wx/514033.html
- https://cn-sec.com/archives/tag/ashx
---

# 深科特LEAN /Handler/FileSync.ashx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3npRUrazI2s8BWj6lUqbvDVGfxQYeFuLbNaD4QDjY2dRBFoRjkWPsgxUDyC2dkMiz-t4eCk3LW5sshqwLR0WA3AiHXjLnw0hIuIu4y5Di0pswA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：深科特LEAN
- **收录日期**：2026-01-23
- **PoC 状态**：Not yet public

## 描述

深科特LEAN MES系统是一款制造执行系统，其/Handler/FileSync.ashx接口存在路径遍历漏洞。攻击者可通过构造包含文件路径的sourceFileUrl参数，读取服务器上的任意敏感文件（如C:\\Windows\\win.ini、C:\\Windows\\System32\\drivers\\etc\\hosts等），导致服务器敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/lean-mes-FileSync-fileupload-rce-ssrf-filerad.html
- http://cn-sec.com/archives/5130743.html
- https://www.gm7.org/archives/59836
- https://security.zone.ci/secarticles/wx/514033.html
- https://cn-sec.com/archives/tag/ashx
