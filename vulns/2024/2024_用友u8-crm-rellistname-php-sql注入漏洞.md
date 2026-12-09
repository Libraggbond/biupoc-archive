---
title: 用友U8+CRM rellistname.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8+
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KlqngNCrSbw7z2UheMHq0X_rdZdxeXP1aNE4_YKT8qwl9nMANMtf0HZZHcJn-M6C_460yDbJZBvtxVGtcWT3uPeR-fZk
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E6%8E%A5%E5%8F%A3rellistname.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8525.html
- https://www.secevery.com/toBugInfo?id=1862102871317463042
- https://blog.csdn.net/idhalashao/article/details/144325295
- https://cn-sec.com/archives/3522173.html
- https://www.6cloudtech.com/portal/article/index/id/1432.html
- https://www.6cloudtech.com/portal/article/index/id/1454.html
- https://github.com/Nriver/wy876-POC
- https://mrxn.net/jswz/yonyon-u8crm-pub-objectview-ID-sqli.html
---

# 用友U8+CRM rellistname.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KlqngNCrSbw7z2UheMHq0X_rdZdxeXP1aNE4_YKT8qwl9nMANMtf0HZZHcJn-M6C_460yDbJZBvtxVGtcWT3uPeR-fZk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

用友U8 CRM客户关系管理系统是一款专业的企业级CRM软件，旨在帮助企业高效管理客户关系、提升销售业绩和提供优质的客户服务。用友U8+CRM/config/rellistname.php 文件多个方法存在SQL注入漏洞，未经身份验证的攻击者通过漏洞执行任意SQL语句.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E6%8E%A5%E5%8F%A3rellistname.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8525.html
- https://www.secevery.com/toBugInfo?id=1862102871317463042
- https://blog.csdn.net/idhalashao/article/details/144325295
- https://cn-sec.com/archives/3522173.html
- https://www.6cloudtech.com/portal/article/index/id/1432.html
- https://www.6cloudtech.com/portal/article/index/id/1454.html
- https://github.com/Nriver/wy876-POC
- https://mrxn.net/jswz/yonyon-u8crm-pub-objectview-ID-sqli.html
