---
title: Jboss渗透测试工具jexboss存在后门
cve: ''
severity: 高危
type: 后门
vendor: ''
product: Jboss
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_9Gx6tAfjigy6d1V-oAPnh2KEf8r5FxVHgVVP8_FAIf4t-rbuuocaG0qeiZvxv_VBWYlStP5cWxxCQDY-egwA4unFw
references:
- https://www.ddpoc.com/DVB-2021-2255.html
---

# Jboss渗透测试工具jexboss存在后门

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_9Gx6tAfjigy6d1V-oAPnh2KEf8r5FxVHgVVP8_FAIf4t-rbuuocaG0qeiZvxv_VBWYlStP5cWxxCQDY-egwA4unFw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：后门
- **影响产品**：Jboss
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

jexboss是一个使用Python编写的Jboss漏洞检测利用工具，利用此工具检测jboss网站时，在获取webshell时会留下一个后门/jexws4/jexws4.jsp，从远端拉取war包执行恶意程序。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2255.html
