---
title: 天锐绿盾 exportReady.do 存在数据库备份信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄漏
vendor: 天锐绿盾
product: 天锐绿盾
published: '2025-11-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/y8k5b0m6Y0Ei9FcKMVcMU0ySeyNgzLHs6t-XZYVhxNXS-MPi1fTWjASfrmiEi0rYH0innSBEeJBzj9HivyzqzahayWAds5PzvjHSKmwkdcKlYs4f3apyYw7a_tQD-Q
references:
- https://mrxn.net/jswz/trwfe-exportReady-data-leak.html
- https://www.ddpoc.com/DVB-2025-10327.html
- https://cn-sec.com/archives/4652194.html
- https://mrxn.net/page/10
- https://avd.aliyun.com/detail?id=AVD-2024-1731013
---

# 天锐绿盾 exportReady.do 存在数据库备份信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y8k5b0m6Y0Ei9FcKMVcMU0ySeyNgzLHs6t-XZYVhxNXS-MPi1fTWjASfrmiEi0rYH0innSBEeJBzj9HivyzqzahayWAds5PzvjHSKmwkdcKlYs4f3apyYw7a_tQD-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：天锐绿盾
- **收录日期**：2025-11-11
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统是一款专注于企业数据安全与合规管理的智能审批平台，深度融合文档加密、权限管控与流程自动化，为企业提供从文件创建、流转到归档的全生命周期安全管控。攻击者课通过构造恶意请求获取系统主机数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-exportReady-data-leak.html
- https://www.ddpoc.com/DVB-2025-10327.html
- https://cn-sec.com/archives/4652194.html
- https://mrxn.net/page/10
- https://avd.aliyun.com/detail?id=AVD-2024-1731013
