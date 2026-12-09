---
title: 泛微 e-cology10 /papi/em/transform/downLoadSyslog 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 泛微
product: 泛微e-cology10
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ySNzmaZzLPegG8kXvvmcOja09WwODMO6UkWDD-njhMF3uzh8Trm_PBZGJ_20U0R6q4YDmL_mPb5LAoc4jxdTI2ubXvYLmILOgeITPuGBgjQzlYyz5LlzO0RU7sUaOa8
references:
- https://cn-sec.com/archives/2730896.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology-FileDownload%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3435379.html
- https://github.com/admin772/POC/blob/main/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology-FileDownload%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# 泛微 e-cology10 /papi/em/transform/downLoadSyslog 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ySNzmaZzLPegG8kXvvmcOja09WwODMO6UkWDD-njhMF3uzh8Trm_PBZGJ_20U0R6q4YDmL_mPb5LAoc4jxdTI2ubXvYLmILOgeITPuGBgjQzlYyz5LlzO0RU7sUaOa8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：泛微e-cology10
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

泛微&nbsp;e-cology 10（Weaver e-cology 10）是上海泛微网络科技股份有限公司推出的一款企业级协同管理平台，该产品旨在帮助企业实现内部办公自动化和流程管理，涵盖公文管理、会议管理、人力资源、行政管理、信息发布等核心业务模块，广泛应用于政府机构及各类企事业单位。泛微cology10 /papi/em/transform/downLoadSyslog 接口存在文件读取漏洞，攻击者可读取服务器任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2730896.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology-FileDownload%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3435379.html
- https://github.com/admin772/POC/blob/main/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology-FileDownload%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
