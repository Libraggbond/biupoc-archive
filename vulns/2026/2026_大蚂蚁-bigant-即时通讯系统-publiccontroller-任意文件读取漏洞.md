---
title: 大蚂蚁 (BigAnt) 即时通讯系统 PublicController 任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取,信息泄漏
vendor: ''
product: 大蚂蚁BigAnt
published: '2026-02-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6tEHt50h0dN9sOqTSxPRW17wQxS4RXwFgZ3CazOgyYE_PJiFRGOU5ed3crOfkC7VYc28HIuQIBDsHbgjaBe69bx5q2fULov_OZd39cKLXZSiMGGT6-4udO8xUfS3ekgBQbc84CoesjZkmQ
references:
- https://mrxn.net/jswz/bigant-Public-download.html
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://www.ddpoc.com/DVB-2024-6232.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
---

# 大蚂蚁 (BigAnt) 即时通讯系统 PublicController 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6tEHt50h0dN9sOqTSxPRW17wQxS4RXwFgZ3CazOgyYE_PJiFRGOU5ed3crOfkC7VYc28HIuQIBDsHbgjaBe69bx5q2fULov_OZd39cKLXZSiMGGT6-4udO8xUfS3ekgBQbc84CoesjZkmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取,信息泄漏
- **影响产品**：大蚂蚁BigAnt
- **收录日期**：2026-02-26
- **PoC 状态**：Not yet public

## 描述

BigAnt系统的 PublicController download接口存在任意文件读取/下载漏洞，攻击者可以通过特殊的参数绕过系统限制，读取系统上任意文件内容，造成敏感内容泄露或为进一步攻击做准备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/bigant-Public-download.html
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://www.ddpoc.com/DVB-2024-6232.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
