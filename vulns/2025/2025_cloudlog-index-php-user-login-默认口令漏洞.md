---
title: Cloudlog /index.php/user/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: magicbug
product: Cloudlog
published: '2025-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DxwHlDswkCMsRi2Jzy1NKTvXu-p31Krh48sCTVr0rULwSdALfs0HYtbe8LAMydq8fSYENltf64PKqQcArASlJVlhST1PY-5q9etqWg
references:
- https://github.com/magicbug/Cloudlog/issues/83
- https://cn-sec.com/archives/3286234.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9Frequest_form%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://pentest-tools.com/vulnerabilities-exploits/cloudlog-sql-injection_29290
- https://github.com/magicbug/Cloudlog
- https://github.com/Nriver/wy876-POC
---

# Cloudlog /index.php/user/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DxwHlDswkCMsRi2Jzy1NKTvXu-p31Krh48sCTVr0rULwSdALfs0HYtbe8LAMydq8fSYENltf64PKqQcArASlJVlhST1PY-5q9etqWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：Cloudlog
- **收录日期**：2025-02-08
- **PoC 状态**：Not yet public

## 描述

Cloudlog是一个自托管的PHP应用程序，允许您在任何地方记录业余无线电联系人。你所需要的只是一个网络浏览器和活跃的互联网连接。Cloudlog存在默认管理账户m0abc/demo。攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/magicbug/Cloudlog/issues/83
- https://cn-sec.com/archives/3286234.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Cloudlog/Cloudlog%E7%B3%BB%E7%BB%9Frequest_form%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://pentest-tools.com/vulnerabilities-exploits/cloudlog-sql-injection_29290
- https://github.com/magicbug/Cloudlog
- https://github.com/Nriver/wy876-POC
