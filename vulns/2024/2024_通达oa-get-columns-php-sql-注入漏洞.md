---
title: 通达OA /get_columns.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,两高一弱
vendor: 通达
product: 通达OA
published: '2024-09-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NcIb5nSrfPMA3OwhRLIFTvji1vLv9DSYhqKwi38fJUdJBXJ0vGcJp5gketoYJR0P3bsOjfW4SGNaX6CmUIb3UDzrQH68
references:
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://stack.chaitin.com/vuldb/detail/d713d3b3-ef58-47d3-8033-3673bd3c0c47
---

# 通达OA /get_columns.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NcIb5nSrfPMA3OwhRLIFTvji1vLv9DSYhqKwi38fJUdJBXJ0vGcJp5gketoYJR0P3bsOjfW4SGNaX6CmUIb3UDzrQH68) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,两高一弱
- **影响产品**：通达OA
- **收录日期**：2024-09-27
- **PoC 状态**：Not yet public

## 描述

通达OA（Office Anywhere网络智能办公系统）是由北京通达信科科技有限公司自主研发的协同办公自动化软件，是与中国企业管理实践相结合形成的综合管理办公平台。通达OA /get_columns.php 接口存在SQL注入。攻击者可以利用 SQL 注入漏洞获取数据库中的信息，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://stack.chaitin.com/vuldb/detail/d713d3b3-ef58-47d3-8033-3673bd3c0c47
