---
title: 锐捷EG易网关phpinfo.view.php信息泄露
cve: ''
severity: 中危
type: 信息泄漏
vendor: 锐捷
product: 锐捷EG易网关
published: '2021-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8mDEzurt58JB2Ak5P8hrznIHAKLNNxEgYKEk94lcSNweP_I8MEByJcaeqaqFk87lVSfDLNwqWS5zWgWyEVAnk8wNC90PYQ
references:
- https://www.ddpoc.com/DVB-2021-2747.html
---

# 锐捷EG易网关phpinfo.view.php信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8mDEzurt58JB2Ak5P8hrznIHAKLNNxEgYKEk94lcSNweP_I8MEByJcaeqaqFk87lVSfDLNwqWS5zWgWyEVAnk8wNC90PYQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：锐捷EG易网关
- **收录日期**：2021-09-01
- **PoC 状态**：Not yet public

## 描述

锐捷EG易网关存在phpinfo信息泄露，任何人都可以直接查看phpinfo内容，泄露服务器PHP配置信息以及网站跟目录，为黑客做下一步攻击铺垫。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2747.html
