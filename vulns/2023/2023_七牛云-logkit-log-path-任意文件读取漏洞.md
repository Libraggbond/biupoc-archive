---
title: 七牛云 logkit log_path 任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: 七牛云logkit
published: '2023-07-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/m3FWPdARqsyCAFQ8RxD4iErDGETFqpl7Md2_R9w_jhV4vHdZ27E68mZs2Fg6gFFlMx9j6hfzuzQCQODSaQfuR0G-PCPJbnbccZHY
references:
- https://www.ddpoc.com/DVB-2023-4668.html
---

# 七牛云 logkit log_path 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/m3FWPdARqsyCAFQ8RxD4iErDGETFqpl7Md2_R9w_jhV4vHdZ27E68mZs2Fg6gFFlMx9j6hfzuzQCQODSaQfuR0G-PCPJbnbccZHY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：七牛云logkit
- **收录日期**：2023-07-06
- **PoC 状态**：Not yet public

## 描述

七牛云logkit是非常强大的服务器代理，用于收集和发送日志和指标，具有易于使用的Web控制台。该系统v1.4.1版本配合读取的文件写入Web目录将会使攻击者读取到服务器任意文件，造成服务器敏感信息泄漏

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4668.html
