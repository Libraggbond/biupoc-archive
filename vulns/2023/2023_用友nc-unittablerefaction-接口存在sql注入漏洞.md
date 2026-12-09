---
title: 用友NC UnitTableRefAction 接口存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2023-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7RkB-yjZn0RTkl9WWr7ClaEOXjSxLO4jEnvHSAIJ2uqOKCsiFIKOwwSZqPj3KPsLMFoXn3U55SdBdWnZVS3Ko410EPbFCRhvJS1IsIJYPLWGBA
references:
- https://zone.ci/aliyun/ali_nonvd/265989.html
- https://zone.ci/e/tags/?tagname=yonyouncunit
- https://www.cnblogs.com/haidragon/p/16851987.html
- https://zone.ci/e/tags/index.php?page=334&tagname=sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E&line=25&tempid=11
- https://zone.ci/e/tags/?tagname=yonyou
- https://www.zhousa.com/archives/55232.html
---

# 用友NC UnitTableRefAction 接口存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7RkB-yjZn0RTkl9WWr7ClaEOXjSxLO4jEnvHSAIJ2uqOKCsiFIKOwwSZqPj3KPsLMFoXn3U55SdBdWnZVS3Ko410EPbFCRhvJS1IsIJYPLWGBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2023-06-13
- **PoC 状态**：Not yet public

## 描述

用友 NC 旧版本的 UnitTableRefAction 接口存在SQL注入漏洞，攻击者可构造恶意请求执行SQL语句，造成数据库敏感信息泄漏等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nonvd/265989.html
- https://zone.ci/e/tags/?tagname=yonyouncunit
- https://www.cnblogs.com/haidragon/p/16851987.html
- https://zone.ci/e/tags/index.php?page=334&tagname=sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E&line=25&tempid=11
- https://zone.ci/e/tags/?tagname=yonyou
- https://www.zhousa.com/archives/55232.html
