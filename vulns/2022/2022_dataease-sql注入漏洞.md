---
title: DataEase SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: dataease
product: DataEase
published: '2022-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wS9fBcq461QssJX3NNZnJQS4qAnmGkAVLT1Id0YJAB14xKMwhh0Mythix0EyRCFG0w
references:
- https://avd.aliyun.com/detail?id=AVD-2023-28437
- https://blog.csdn.net/qq_33530840/article/details/140019556
- https://github.com/dataease/dataease/issues/510
- https://www.cnblogs.com/fuchangjiang/p/17683955.html
- https://ryze-t.com/2024/05/09/Dataease%E6%BC%8F%E6%B4%9E/
- https://blog.fit2cloud.com/?p=f77897a6-0c63-4aea-8ec1-c447cf2e7173
- https://zone.ci/aliyun/ali_nvd/24473.html
- https://cn-sec.com/archives/1914720.html
- https://blog.fit2cloud.com/?p=6b11641c-a1a1-457b-8aa9-9d0dcaa8dc59
- https://github.com/dataease/dataease/security/advisories/GHSA-r39x-fcc6-47g4
- https://nvd.nist.gov/vuln/detail/CVE-2023-28437
- https://github.com/dataease/dataease/releases
---

# DataEase SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wS9fBcq461QssJX3NNZnJQS4qAnmGkAVLT1Id0YJAB14xKMwhh0Mythix0EyRCFG0w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：DataEase
- **收录日期**：2022-07-29
- **PoC 状态**：Not yet public

## 描述

DataEase是一个开源的数据可视化分析工具。用于帮助用户快速分析数据并洞察业务趋势，从而实现业务的改进与优化。 DataEase v1.11.1 存在SQL注入漏洞，该漏洞源于普通权限用户可调用 /dataset/table/sqlPreview 接口。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2023-28437
- https://blog.csdn.net/qq_33530840/article/details/140019556
- https://github.com/dataease/dataease/issues/510
- https://www.cnblogs.com/fuchangjiang/p/17683955.html
- https://ryze-t.com/2024/05/09/Dataease%E6%BC%8F%E6%B4%9E/
- https://blog.fit2cloud.com/?p=f77897a6-0c63-4aea-8ec1-c447cf2e7173
- https://zone.ci/aliyun/ali_nvd/24473.html
- https://cn-sec.com/archives/1914720.html
- https://blog.fit2cloud.com/?p=6b11641c-a1a1-457b-8aa9-9d0dcaa8dc59
- https://github.com/dataease/dataease/security/advisories/GHSA-r39x-fcc6-47g4
- https://nvd.nist.gov/vuln/detail/CVE-2023-28437
- https://github.com/dataease/dataease/releases
