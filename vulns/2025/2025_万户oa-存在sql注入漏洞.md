---
title: 万户OA 存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 万户
product: 万户OA
published: '2025-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1feKVMp0Jt6q20EEeLi1fxAszRspQMhsKjYtMt6dEZpIsseyrjGv6GTBO_Pt1ri_vHO7Esm9f_n_
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E4%B8%87%E6%88%B7OA-showResult.action-%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3filesendcheck_gd.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/defaultroot-ezOFFICE-selectPopTable-sqli.html
- https://cloud.tencent.com/developer/article/2443508
- https://www.secevery.com/toBugInfo?id=1878757606061555713
- https://www.cnblogs.com/pursue-security/p/17764549.html
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2461567.html
- https://qkl.seebug.org/vuldb/ssvid-96185
- https://mrxn.net/jswz/defaultroot-ezOFFICE-ajax_checkUserNum-sqli.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-064031
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2023-5689.html
---

# 万户OA 存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1feKVMp0Jt6q20EEeLi1fxAszRspQMhsKjYtMt6dEZpIsseyrjGv6GTBO_Pt1ri_vHO7Esm9f_n_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万户OA
- **收录日期**：2025-07-19
- **PoC 状态**：Not yet public

## 描述

万户OA 存在sql注入漏洞,攻击者可以构造恶意sql语句并执行，获取数据库敏感信息以及权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E4%B8%87%E6%88%B7OA-showResult.action-%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3filesendcheck_gd.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/defaultroot-ezOFFICE-selectPopTable-sqli.html
- https://cloud.tencent.com/developer/article/2443508
- https://www.secevery.com/toBugInfo?id=1878757606061555713
- https://www.cnblogs.com/pursue-security/p/17764549.html
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2461567.html
- https://qkl.seebug.org/vuldb/ssvid-96185
- https://mrxn.net/jswz/defaultroot-ezOFFICE-ajax_checkUserNum-sqli.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-064031
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2023-5689.html
