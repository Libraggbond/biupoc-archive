---
title: 天地伟业 Easy7 /Easy7/rest/file/downloadWordRecord 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 天地伟业
product: 天地伟业Easy7
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2Hsb_0zWdrjM_-2nDPHICp0jqtAEsQEA_qsxxC3mT2sqnsj_40UKEr7OT7K0txSPpppm6c78DGw74lw3reLiQHH7dIRQTw0VXGCt330CGTiZCO0KwdBRJmZ85lL429Y
references:
- https://mrxn.net/jswz/easy7-file-downloadWordRecord-file-read.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://www.gm7.org/archives/46904
- https://security.zone.ci/secarticles/wx/502366.html
- https://cn-sec.com/archives/4714568.html
---

# 天地伟业 Easy7 /Easy7/rest/file/downloadWordRecord 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2Hsb_0zWdrjM_-2nDPHICp0jqtAEsQEA_qsxxC3mT2sqnsj_40UKEr7OT7K0txSPpppm6c78DGw74lw3reLiQHH7dIRQTw0VXGCt330CGTiZCO0KwdBRJmZ85lL429Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：天地伟业Easy7
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

天地伟业 Easy7 系统的 /Easy7/rest/file/downloadWordRecord 接口存在文件读取漏洞，攻击者可通过构造 fileName 参数传入路径遍历字符（../../），读取服务器上的敏感文件（如系统配置文件、进程命令行、web配置等），无需授权即可获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/easy7-file-downloadWordRecord-file-read.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://www.gm7.org/archives/46904
- https://security.zone.ci/secarticles/wx/502366.html
- https://cn-sec.com/archives/4714568.html
