---
title: 时空智友ERP系统 /formservice updater.uploadStudioFile 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 时空智友
product: 时空智友ERP系统
published: '2026-06-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8WGnl3GbmH0EAsuDj6UociElDrQ8-aIr0mduQ5lvWkkdGp8v67BA8uUpyzVbFYrt53L6JuEm4rP0zZNSWEi745fdFe_Js8haokEwudBnoAODFD-rJ77mjiLqSp9ce-v9UDb0LZb8Puxc
references:
- https://gobysec.net/updates#
---

# 时空智友ERP系统 /formservice updater.uploadStudioFile 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8WGnl3GbmH0EAsuDj6UociElDrQ8-aIr0mduQ5lvWkkdGp8v67BA8uUpyzVbFYrt53L6JuEm4rP0zZNSWEi745fdFe_Js8haokEwudBnoAODFD-rJ77mjiLqSp9ce-v9UDb0LZb8Puxc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：时空智友ERP系统
- **收录日期**：2026-06-25
- **PoC 状态**：Not yet public

## 描述

时空智友ERP系统是北京时空智友科技有限公司推出的一款面向制造企业的企业资源计划（ERP）管理系统，涵盖采购管理、销售管理、库存管理、生产管理、财务管理等核心业务模块，广泛应用于制造业的数字化转型场景。时空智友ERP系统 /formservice 接口存在任意文件上传漏洞，攻击者可通过 updater.uploadStudioFile 服务传递文件内容，在服务器上写入恶意JSP文件，获取服务器控制权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
