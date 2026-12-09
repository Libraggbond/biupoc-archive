---
title: 亿赛通 EmailAuditService 不安全的反序列化漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: EmailAuditService
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pewO3leKD2AU4yGnqRZu1AlZ3jV4Heas3u330i1BQTX4z9uec1zoj079O9wbjwqXMBUth1Ejlmw_l7WAW2QkYjwQFbnzxKQL8c4fYye_WM1boRvXuA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdocRenewApp%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://0xf4n9x.github.io/cdg-xstream-deserialization-arbitrary-file-upload.html
- https://get-shell.com/3601.html
- https://github.com/0xf4n9x/CDGXStreamDeserRCE
- https://www.ddpoc.com/DVB-2024-5852.html
- https://blog.csdn.net/qq_36197704/article/details/119458421
- https://caidaome.com/?post=717
- https://stack.chaitin.com/vuldb/detail/49323d29-68eb-4fe9-ba5a-b8eb13345de0
- https://zhuanlan.zhihu.com/p/651945065
- https://www.cnblogs.com/fuchangjiang/p/17718451.html
---

# 亿赛通 EmailAuditService 不安全的反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pewO3leKD2AU4yGnqRZu1AlZ3jV4Heas3u330i1BQTX4z9uec1zoj079O9wbjwqXMBUth1Ejlmw_l7WAW2QkYjwQFbnzxKQL8c4fYye_WM1boRvXuA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：EmailAuditService
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

亿赛通 EmailAuditService XStream组件中存在不安全的反序列化漏洞。该漏洞是由于EmailAuditService接口对用户输入验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdocRenewApp%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://0xf4n9x.github.io/cdg-xstream-deserialization-arbitrary-file-upload.html
- https://get-shell.com/3601.html
- https://github.com/0xf4n9x/CDGXStreamDeserRCE
- https://www.ddpoc.com/DVB-2024-5852.html
- https://blog.csdn.net/qq_36197704/article/details/119458421
- https://caidaome.com/?post=717
- https://stack.chaitin.com/vuldb/detail/49323d29-68eb-4fe9-ba5a-b8eb13345de0
- https://zhuanlan.zhihu.com/p/651945065
- https://www.cnblogs.com/fuchangjiang/p/17718451.html
