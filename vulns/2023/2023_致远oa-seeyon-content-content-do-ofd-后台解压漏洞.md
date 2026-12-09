---
title: 致远OA /seeyon/content/content.do ofd 后台解压漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 致远
product: 致远OA
published: '2023-06-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C7EH4ZK7jGDSOvuK2eWOnyTdT-ZaoS9GNMfjciAKfux8BmfEGu9WfZvFOnygjm79HCW2AfVKLyGNkn-qgnS2x5PbT4QoKeiPPAPQ93at
references:
- https://stack.chaitin.com/vuldb/detail/3dc9b36a-7a99-4a6f-bafe-8c3c86df12b7
---

# 致远OA /seeyon/content/content.do ofd 后台解压漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C7EH4ZK7jGDSOvuK2eWOnyTdT-ZaoS9GNMfjciAKfux8BmfEGu9WfZvFOnygjm79HCW2AfVKLyGNkn-qgnS2x5PbT4QoKeiPPAPQ93at) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：致远OA
- **收录日期**：2023-06-01
- **PoC 状态**：Not yet public

## 描述

致远OA /seeyon/content/content.do 接口调用的 OfdJavaZipUtil.unzip 方法存在 zipslip 解压漏洞，可导致任意文件上传

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/3dc9b36a-7a99-4a6f-bafe-8c3c86df12b7
