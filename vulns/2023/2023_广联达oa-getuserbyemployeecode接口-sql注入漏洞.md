---
title: 广联达OA getuserbyemployeecode接口 sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 广联达
product: 广联达OA
published: '2023-09-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8ZbTpqAw1UhHLymGR6UMeQuQy-d5fjW0IvksUNv31TC5hfR-DlgoiTqXxmw4HJRNexc_aDz136wVQYX4TZT-HJaRUn0hsksQSj4aGB3BOxVuFg
references:
- https://www.ddpoc.com/DVB-2023-5167.html
---

# 广联达OA getuserbyemployeecode接口 sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8ZbTpqAw1UhHLymGR6UMeQuQy-d5fjW0IvksUNv31TC5hfR-DlgoiTqXxmw4HJRNexc_aDz136wVQYX4TZT-HJaRUn0hsksQSj4aGB3BOxVuFg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：广联达OA
- **收录日期**：2023-09-24
- **PoC 状态**：Not yet public

## 描述

广联达科技股份有限公司作为数字建筑平台服务商,围绕工程项目的全生命周期,为客户提供数字化软硬件产品、解决方案及相关服务。linkworksEmailAccountOrgUserService处存在sql注入，可对系统执行sql操作，获取数据库等信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5167.html
