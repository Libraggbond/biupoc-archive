---
title: 致远OA /getAjaxDataServlet 路径存在XML实体注入
cve: ''
severity: 高危
type: XXE
vendor: 致远
product: 致远OA
published: '2023-08-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CYONkVjUxCP4IX1swgJoN70seUZP-lcHMwh3my9ayCpdEXY1vQU0wj1bE_SdPVlKfJY-TIyUv3dIZgWspWWYI4Zqqq6hVG-tSLlGmYkEbRHU-pM
references:
- https://stack.chaitin.com/vuldb/detail/7f886a87-6401-4548-838c-eea75332b9e9
---

# 致远OA /getAjaxDataServlet 路径存在XML实体注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CYONkVjUxCP4IX1swgJoN70seUZP-lcHMwh3my9ayCpdEXY1vQU0wj1bE_SdPVlKfJY-TIyUv3dIZgWspWWYI4Zqqq6hVG-tSLlGmYkEbRHU-pM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：致远OA
- **收录日期**：2023-08-10
- **PoC 状态**：Not yet public

## 描述

在致远OA 中攻击者可通过构造恶意数据向 /getAjaxDataServlet 路径发起请求，从而导致任意文件读取，配合其它漏洞可达到在目标服务器上执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/7f886a87-6401-4548-838c-eea75332b9e9
