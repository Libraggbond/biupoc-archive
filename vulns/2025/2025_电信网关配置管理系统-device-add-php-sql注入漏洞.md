---
title: 电信网关配置管理系统 device_add.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 电信网关配置管理系统
published: '2025-01-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eCPRmrZXL3t7Xbt6bXJUz1dHr0Eyf7iCItmPD3fpTyCbowyJT2apktm_yX14OW2A7AfPm7ASBn6Nvl7rpr_8eO73x1tvGZ6L6uj4zdehLatf01XDJRwbtg
references:
- https://www.secevery.com/toBugList?page=59
- https://www.cnblogs.com/lovesaber157/p/18186778
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-34321
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/IOT%E5%AE%89%E5%85%A8/%E7%94%B5%E4%BF%A1/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F.md
- https://www.hackjie.com/docs/3238.html
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E7%94%B5%E4%BF%A1/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2858983.html
---

# 电信网关配置管理系统 device_add.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eCPRmrZXL3t7Xbt6bXJUz1dHr0Eyf7iCItmPD3fpTyCbowyJT2apktm_yX14OW2A7AfPm7ASBn6Nvl7rpr_8eO73x1tvGZ6L6uj4zdehLatf01XDJRwbtg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：电信网关配置管理系统
- **收录日期**：2025-01-07
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugList?page=59
- https://www.cnblogs.com/lovesaber157/p/18186778
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-34321
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/IOT%E5%AE%89%E5%85%A8/%E7%94%B5%E4%BF%A1/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F.md
- https://www.hackjie.com/docs/3238.html
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/%E7%BD%91%E7%BB%9C%E8%AE%BE%E5%A4%87%E6%BC%8F%E6%B4%9E/%E7%94%B5%E4%BF%A1/%E7%94%B5%E4%BF%A1%E7%BD%91%E5%85%B3%E9%85%8D%E7%BD%AE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2858983.html
