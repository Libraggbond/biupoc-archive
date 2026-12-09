---
title: 用友U8 渠道管理(高级版) /business/common/toviewspecial.jsp 目录遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: 用友
product: 用友U8
published: '2025-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BO3E9bvtb2Dk9S0B8XvRVFkBWMoU3hrWwjbpuLsCcH9qX-0x0lWFPUryl_ttDmaHl3_i8Rbyb95qX5XdNAGVErHuQCwvFlfGXsHxcCX--ZjYcOPEttPNGDqzwaAK31kURGVe-icODjyq-JIpOgXYxF0
references:
- https://mrxn.net/jswz/yonyou-business-common-toviewspecial-fileread.html
- https://www.wlaqsys.com/archives/12296
- https://idocdown.com/app/articles/blogs/detail/16956
- https://mp.weixin.qq.com/s?__biz=MzUyNzk1NjA5MQ==&mid=2247483745&idx=1&sn=64c2ece723cfe88bb0e044392fe14936
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
---

# 用友U8 渠道管理(高级版) /business/common/toviewspecial.jsp 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BO3E9bvtb2Dk9S0B8XvRVFkBWMoU3hrWwjbpuLsCcH9qX-0x0lWFPUryl_ttDmaHl3_i8Rbyb95qX5XdNAGVErHuQCwvFlfGXsHxcCX--ZjYcOPEttPNGDqzwaAK31kURGVe-icODjyq-JIpOgXYxF0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：用友U8
- **收录日期**：2025-09-26
- **PoC 状态**：Not yet public

## 描述

用友U8 渠道管理(高级版)是一款企业管理软件，主要用于企业的渠道管理和业务流程优化。该软件的 toviewspecial.jsp 接口存在路径遍历漏洞，攻击者可以通过构造恶意请求访问服务器上的任意文件，可能导致敏感信息泄露或系统被进一步攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-business-common-toviewspecial-fileread.html
- https://www.wlaqsys.com/archives/12296
- https://idocdown.com/app/articles/blogs/detail/16956
- https://mp.weixin.qq.com/s?__biz=MzUyNzk1NjA5MQ==&mid=2247483745&idx=1&sn=64c2ece723cfe88bb0e044392fe14936
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
