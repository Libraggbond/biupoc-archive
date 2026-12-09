---
title: DSMall 开源多用户商城系统存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: DSMall
published: '2023-09-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/My3WlyC0wU04BEG6dM4tuYFdWS2-gEEdbNLmu2HKi7XxEkaBaPWvak3ayK1EmkN-1FfCyc5O2cIvJs6lLlH22HszOREg6n3NZ8gl6P7jQRFE2w
references:
- https://www.ddpoc.com/DVB-2023-5182.html
---

# DSMall 开源多用户商城系统存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/My3WlyC0wU04BEG6dM4tuYFdWS2-gEEdbNLmu2HKi7XxEkaBaPWvak3ayK1EmkN-1FfCyc5O2cIvJs6lLlH22HszOREg6n3NZ8gl6P7jQRFE2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：DSMall
- **收录日期**：2023-09-27
- **PoC 状态**：Not yet public

## 描述

DSMall是长沙德尚网络科技有限公司开发的多用户商城系统，基于thinkphp框架开发，其中5.x版本存在前台SQL注入漏洞，攻击者利用漏洞可获取数据库敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5182.html
