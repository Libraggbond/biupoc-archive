---
title: 普华PowerPMS系统越权数据泄露漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: ''
published: '2026-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LdOEM5CL5fYLojWX3knLtL7I2LXXNk8yo-M2d9kXdiUdCnARRyOzGUPlF_R63XpDcBMgM48B7a5IJUc8vZDOKMsWsGd2P-E
references:
- https://www.ddpoc.com/DVB-2026-11560.html
---

# 普华PowerPMS系统越权数据泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LdOEM5CL5fYLojWX3knLtL7I2LXXNk8yo-M2d9kXdiUdCnARRyOzGUPlF_R63XpDcBMgM48B7a5IJUc8vZDOKMsWsGd2P-E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **收录日期**：2026-08-06
- **PoC 状态**：Not yet public

## 描述

GetDataJson 数据集查询接口无需身份认证即可直接访问，datasetCode参数用于指定后台查询数据集。攻击者直接构造请求，无需登录系统，接口返回系统全部用户数据集，响应中包含登录账号、姓名、用户唯一ID、密码哈希、管理员标记、登录时间、账号状态等大量敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11560.html
