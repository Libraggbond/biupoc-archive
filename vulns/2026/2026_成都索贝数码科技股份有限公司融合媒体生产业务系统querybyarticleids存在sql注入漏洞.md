---
title: 成都索贝数码科技股份有限公司融合媒体生产业务系统queryByArticleIds存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 索贝
product: 融合媒体生产业务系统
published: '2026-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4qy7Z0jWoW4C3cu_EIbdKHqjIX-SWWsebL6OyflkD3UD7kTVXOEvRPqK5GguoZu51qIpeipzW2lJcXMCoUj-p8odkn6W9CC15tiewBgFbJn72lTGkhGK0vPmE5OePVKeEVgQF1hjVbW7agO-AXUgBMnWZXxG5lpmceUDy-6PLYqTPDsZ5PIJIwM
references:
- https://www.ddpoc.com/DVB-2026-10936.html
---

# 成都索贝数码科技股份有限公司融合媒体生产业务系统queryByArticleIds存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4qy7Z0jWoW4C3cu_EIbdKHqjIX-SWWsebL6OyflkD3UD7kTVXOEvRPqK5GguoZu51qIpeipzW2lJcXMCoUj-p8odkn6W9CC15tiewBgFbJn72lTGkhGK0vPmE5OePVKeEVgQF1hjVbW7agO-AXUgBMnWZXxG5lpmceUDy-6PLYqTPDsZ5PIJIwM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：融合媒体生产业务系统
- **收录日期**：2026-03-11
- **PoC 状态**：Not yet public

## 描述

该漏洞存在于索贝融媒体/mch/BanaArticlelist/queryByArticleIds接口中，由于未对用户输入进行充分验证和过滤，可造成攻击者可执行任意SQL语句，执行非预期的操作，泄漏敏感数据。该漏洞属于高危安全风险，攻击者无需特殊权限即可利用，建议立即升级修复。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-10936.html
