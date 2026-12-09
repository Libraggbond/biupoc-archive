---
title: Cisco Smart Install 客户端-协议滥用
cve: ''
severity: 低危
type: 鉴权绕过
vendor: cisco
product: Cisco Smart Install客户端
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Z9yvJLdwb-WXFHOJXtnyZLSLe1BOL9pRvapkMgsJE6J8YA49RCdYbAWFTgr5nqmD4bWGXQQYF4WhapUpvIpiWRgZLlLV
references:
- https://www.ddpoc.com/DVB-2021-855.html
---

# Cisco Smart Install 客户端-协议滥用

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z9yvJLdwb-WXFHOJXtnyZLSLe1BOL9pRvapkMgsJE6J8YA49RCdYbAWFTgr5nqmD4bWGXQQYF4WhapUpvIpiWRgZLlLV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：鉴权绕过
- **影响产品**：Cisco Smart Install客户端
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Cisco Smart Install 客户端<br>【漏洞描述】<br>该客户端未进行任何鉴权，导致滥用 Smart Install协议可能导致修改 TFTP 服务器设置、通过 TFTP 窃取配置文件、更换 IOS 映像，甚至可能会执行 IOS 命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-855.html
