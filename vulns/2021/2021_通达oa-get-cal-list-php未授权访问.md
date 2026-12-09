---
title: 通达OA get_cal_list.php未授权访问
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: 通达
product: 通达OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eCfKWPJHvmf4gKdKNspCg_4ZR2PmEJUH6hFF0gtx_NwtXgQ07W_33FbzRyIDFi3C60m5lpI9VoYB7H0UrLGfunZR9g
references:
- https://www.ddpoc.com/DVB-2021-2148.html
---

# 通达OA get_cal_list.php未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eCfKWPJHvmf4gKdKNspCg_4ZR2PmEJUH6hFF0gtx_NwtXgQ07W_33FbzRyIDFi3C60m5lpI9VoYB7H0UrLGfunZR9g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：通达OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

通达OA部分版本对general/calendar/arrange/get_cal_list.php文件的访问权限控制有问题，导致攻击者可以直接获取到对应页面的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2148.html
