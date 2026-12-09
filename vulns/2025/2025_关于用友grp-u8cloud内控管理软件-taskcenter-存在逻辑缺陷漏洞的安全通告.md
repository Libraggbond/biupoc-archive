---
title: 关于用友GRP-U8Cloud内控管理软件(taskcenter)存在逻辑缺陷漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友GRP-U8
published: '2025-05-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gJ8ENmGEYCce6-srVgfowdWE8cyq4BSk1BkxFZ0LvvUQ3kl98yHYHCb-zSC-EbvyD04TLfIZTdNdIODGzvI3s8kH6D9LtZisH3_fnHRJxUYB0FxKEe25v2JpG9cM_bdSNnwRGSGmJlRkGQoNjwBvoYLJC09SGpE
references:
- https://www.ufida168.com/case_detail/2980.html
- https://cn-sec.com/archives/3743705.html
- https://www.ufida168.com/case_detail/3851.html
---

# 关于用友GRP-U8Cloud内控管理软件(taskcenter)存在逻辑缺陷漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gJ8ENmGEYCce6-srVgfowdWE8cyq4BSk1BkxFZ0LvvUQ3kl98yHYHCb-zSC-EbvyD04TLfIZTdNdIODGzvI3s8kH6D9LtZisH3_fnHRJxUYB0FxKEe25v2JpG9cM_bdSNnwRGSGmJlRkGQoNjwBvoYLJC09SGpE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友GRP-U8
- **收录日期**：2025-05-14
- **PoC 状态**：Not yet public

## 描述

用友政务公司获知用友GRP-U8Cloud产品接口存在敏感信息泄露的安全漏洞后，第一时间组织团队进行应急响应，分析处理漏洞问题并发布相关解决补丁，并对相关支持人员进行培训。 本次漏洞通过对任务中心(taskcenter)进行拦截分析，对接口xxx/userinfo进行入参变更，非法获取到其他用户的某个敏感信息字段，存在信息泄露的风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/2980.html
- https://cn-sec.com/archives/3743705.html
- https://www.ufida168.com/case_detail/3851.html
