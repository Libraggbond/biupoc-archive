---
title: 金和OA GetFileContent 任意文件读取
cve: ''
severity: 高危
type: 任意文件读取
vendor: 金和
product: JinhuaOA
published: '2025-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O2k97Q3AIPfxvv27K8FnPz9zzBX_OAQFz4EcOXH1eDRklSJhgDpCIkDhQYKWQH4e5DNsQAZHQbj061urEDJmBlYCGHN-
references:
- https://ddpoc.com/DVB-2025-9394.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_C6_UploadFileDownLoadnew%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COAC6-FileDownLoad.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/1482.html
- https://www.cnblogs.com/hmesed/p/16285307.html
- https://stack.chaitin.com/poc/detail/143
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 金和OA GetFileContent 任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O2k97Q3AIPfxvv27K8FnPz9zzBX_OAQFz4EcOXH1eDRklSJhgDpCIkDhQYKWQH4e5DNsQAZHQbj061urEDJmBlYCGHN-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：JinhuaOA
- **收录日期**：2025-06-16
- **PoC 状态**：Not yet public

## 描述

金和OA GetFileContent 接口存在任意文件读取漏洞，未经授权者可通过接口访问任意文件数据，造成大量敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9394.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA_C6_UploadFileDownLoadnew%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COAC6-FileDownLoad.aspx%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/1482.html
- https://www.cnblogs.com/hmesed/p/16285307.html
- https://stack.chaitin.com/poc/detail/143
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
