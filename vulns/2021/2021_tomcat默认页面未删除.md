---
title: Tomcat默认页面未删除
cve: ''
severity: 低危
type: 信息泄漏
vendor: apache
product: Tomcat
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wfS4-cFBx9P-Sux0HjFg6sEG_KCJ5LppMaQBp_qLJz7wkr4ZenQrpuZ5leSw5exEwjfVDHYc
references:
- https://www.ddpoc.com/DVB-2021-2141.html
---

# Tomcat默认页面未删除

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wfS4-cFBx9P-Sux0HjFg6sEG_KCJ5LppMaQBp_qLJz7wkr4ZenQrpuZ5leSw5exEwjfVDHYc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：Tomcat
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

默认安装的tomcat在首页会自动生成默认页面，默认页面可能泄露与apache版本相关的敏感信息与apachemanager后台地址信息。攻击者可能利用该信息对网站进行渗透攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2141.html
