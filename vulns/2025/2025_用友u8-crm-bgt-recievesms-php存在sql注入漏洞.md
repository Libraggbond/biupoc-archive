---
title: 用友U8+crm bgt/recievesms.php存在sql注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友U8 crm
published: '2025-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gwe6pn6O4NIRvSwVrJ3Uutj0qM_gGnI1axqMeHyKB7Xg5cVkqEY63jxdfDYo0ElPiRVaUmRrrxnH1x2RxkfPXhoQ_SEPH81rY8NbtZYdDQ
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3reservationcomplete.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-borrowout-ajaxgetborrowdata-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fgetufvouchdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.yingjikeji.cn/sys-nd/706.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8+CRM%E7%B3%BB%E7%BB%9Fleadconversion.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
- https://juejin.cn/post/7472735368924790794
- http://chanjet.net/m/news.asp?id=41496
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Ffillbacksetting.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3986855.html
- https://bdziyi.com/author/1/page/2/?tab=post&orderby=zibpay_price&type=shop_product
---

# 用友U8+crm bgt/recievesms.php存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gwe6pn6O4NIRvSwVrJ3Uutj0qM_gGnI1axqMeHyKB7Xg5cVkqEY63jxdfDYo0ElPiRVaUmRrrxnH1x2RxkfPXhoQ_SEPH81rY8NbtZYdDQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 crm
- **收录日期**：2025-07-24
- **PoC 状态**：Not yet public

## 描述

该系统存在SQL注入漏洞，攻击者可以构造恶意sql语句并执行，获取数据库敏感信息以及权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3reservationcomplete.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-borrowout-ajaxgetborrowdata-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fgetufvouchdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.yingjikeji.cn/sys-nd/706.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8+CRM%E7%B3%BB%E7%BB%9Fleadconversion.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2024-1751194
- https://juejin.cn/post/7472735368924790794
- http://chanjet.net/m/news.asp?id=41496
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Ffillbacksetting.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3986855.html
- https://bdziyi.com/author/1/page/2/?tab=post&orderby=zibpay_price&type=shop_product
