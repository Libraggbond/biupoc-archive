---
title: 仁和兴业（深圳）软件有限公司仁和云ERPbackupexportall 接口存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: ''
published: '2026-08-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yR8MpWYjvlCyzWVnMYUiU6e6_539KHXIXDppKyI724N8fBy0RK8o8x8pCyySnD2SfY6YS2khQbxb-p2GlyCyfR32LxeLsVfL-LfK9COsao2qJkEt6KQ7xn-ex5OzS7dJQS0j-x7anTSO_e_bW2Gf0ThEZfZv2635NtnpqSU27xp5ee30dA
references:
- https://www.ddpoc.com/DVB-2026-11682.html
---

# 仁和兴业（深圳）软件有限公司仁和云ERPbackupexportall 接口存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yR8MpWYjvlCyzWVnMYUiU6e6_539KHXIXDppKyI724N8fBy0RK8o8x8pCyySnD2SfY6YS2khQbxb-p2GlyCyfR32LxeLsVfL-LfK9COsao2qJkEt6KQ7xn-ex5OzS7dJQS0j-x7anTSO_e_bW2Gf0ThEZfZv2635NtnpqSU27xp5ee30dA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **收录日期**：2026-08-26
- **PoC 状态**：Not yet public

## 描述

仁和云ERP（RENHXY ERP）的 /backupexportall.action 接口在文档读取功能中,攻击者可在未授权的情况下构造 realPath参数指定任意文件路径，读取服务器上的任意敏感文件，造成敏感数据及数据库配置信息泄露，可能导致服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11682.html
