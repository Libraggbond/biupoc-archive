---
title: 契约锁电子签章系统 /login/../utask/upload 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行,两高一弱
vendor: ''
product: 契约锁电子签章系统
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4eAHV2xRNuzgG2icbWRQO0S-cCdHMmFWpka01FLJR_oGu4SL3jNpq7BRCeTLrZRYCBDZEwIpawQZEM0Tg0H4SAftnvBDGr6tGr-2bFF1T8l77nEssODpwgjUJMTxnBBL
references:
- https://www.ddpoc.com/DVB-2025-10223.html
- https://www.ctfiot.com/141004.html
- https://blog.csdn.net/weixin_28607671/article/details/159095664
- https://www.ddpoc.com/DVB-2024-7164.html
- https://github.com/YuSec2021/GeneralPOC/blob/main/%E5%A5%91%E7%BA%A6%E9%94%81%E7%94%B5%E5%AD%90%E7%AD%BE%E7%AB%A0%E7%B3%BB%E7%BB%9FRCE.md
- https://cn-sec.com/archives/2900567.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E5%A5%91%E7%BA%A6%E9%94%81%E7%94%B5%E5%AD%90%E7%AD%BE%E7%AB%A0%E7%B3%BB%E7%BB%9F/%E5%A5%91%E7%BA%A6%E9%94%81%E7%94%B5%E5%AD%90%E7%AD%BE%E7%AB%A0%E5%B9%B3%E5%8F%B0add%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7493.html
- https://cn-sec.com/archives/4160927.html
- https://uckozi.work/+ky15xgcsjt3jfwskpshb2e7484.jspf
---

# 契约锁电子签章系统 /login/../utask/upload 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4eAHV2xRNuzgG2icbWRQO0S-cCdHMmFWpka01FLJR_oGu4SL3jNpq7BRCeTLrZRYCBDZEwIpawQZEM0Tg0H4SAftnvBDGr6tGr-2bFF1T8l77nEssODpwgjUJMTxnBBL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,两高一弱
- **影响产品**：契约锁电子签章系统
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

契约锁电子签章系统是一款联合权威CA机构，为中大型组织提供符合法律规定的电子签章产品。该系统支持与各种管理软件无缝对接，如OA、ERP、CRM、HRM等，使用可靠的数字签名技术确保数据安全。契约锁电子签章系统的 /utask/upload 接口存在命令执行漏洞，攻击者可通过该漏洞在服务器端执行任意代码，写入后门，获取服务器权限，进而控制整个web服务器，导致敏感信息泄露、数据篡改以及业务中断等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-10223.html
- https://www.ctfiot.com/141004.html
- https://blog.csdn.net/weixin_28607671/article/details/159095664
- https://www.ddpoc.com/DVB-2024-7164.html
- https://github.com/YuSec2021/GeneralPOC/blob/main/%E5%A5%91%E7%BA%A6%E9%94%81%E7%94%B5%E5%AD%90%E7%AD%BE%E7%AB%A0%E7%B3%BB%E7%BB%9FRCE.md
- https://cn-sec.com/archives/2900567.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E5%A5%91%E7%BA%A6%E9%94%81%E7%94%B5%E5%AD%90%E7%AD%BE%E7%AB%A0%E7%B3%BB%E7%BB%9F/%E5%A5%91%E7%BA%A6%E9%94%81%E7%94%B5%E5%AD%90%E7%AD%BE%E7%AB%A0%E5%B9%B3%E5%8F%B0add%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7493.html
- https://cn-sec.com/archives/4160927.html
- https://uckozi.work/+ky15xgcsjt3jfwskpshb2e7484.jspf
