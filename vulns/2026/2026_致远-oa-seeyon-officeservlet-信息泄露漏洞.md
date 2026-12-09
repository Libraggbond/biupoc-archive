---
title: 致远 OA /seeyon/officeservlet 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: 致远
product: 致远OA
published: '2026-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KUVGscw0jDFlGXau8wk4Ev7xUMvK50NprOQ2IEYxMkWffXGE53xcjIa-dcKXyxpYyBz4pwPTc3KEf42ILXycw-OIK_TkQ8ab_KOyQ9A
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9COA-A8-V5%E6%8E%A5%E5%8F%A3officeservlet%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://leeyuxun.github.io/%E8%87%B4%E8%BF%9COA%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.html
- https://fanygit.github.io/2023/04/26/%E8%87%B4%E8%BF%9COA%20A8-V5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://cn-sec.com/archives/1851554.html
- https://cloud.tencent.com/developer/article/2437232
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-21991
- https://cn-sec.com/archives/2907591.html
- https://github.com/myh0st/scripts/blob/master/seeyon-officeservlet-fileread.py
---

# 致远 OA /seeyon/officeservlet 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KUVGscw0jDFlGXau8wk4Ev7xUMvK50NprOQ2IEYxMkWffXGE53xcjIa-dcKXyxpYyBz4pwPTc3KEf42ILXycw-OIK_TkQ8ab_KOyQ9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：致远OA
- **收录日期**：2026-03-27
- **PoC 状态**：Not yet public

## 描述

致远OA系统的/seeyon/officeservlet接口存在严重的信息泄露漏洞。该接口由于访问控制缺失，允许未经授权的攻击者直接访问并获取系统的敏感配置信息。根据响应包内容，攻击者可以成功获取到数据库连接信息，包括数据库类型（如MySQL、SQLServer）、IP地址、端口、数据库名、数据库用户名以及经过弱加密或编码处理的密码。响应中的ctpDataSource.password字段包含了数据库连接密码，虽然经过了一定编码（如Base64），但极易被解码还原，导致数据库连接凭证完全暴露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9COA-A8-V5%E6%8E%A5%E5%8F%A3officeservlet%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://leeyuxun.github.io/%E8%87%B4%E8%BF%9COA%E6%BC%8F%E6%B4%9E%E9%9B%86%E5%90%88.html
- https://fanygit.github.io/2023/04/26/%E8%87%B4%E8%BF%9COA%20A8-V5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://cn-sec.com/archives/1851554.html
- https://cloud.tencent.com/developer/article/2437232
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-21991
- https://cn-sec.com/archives/2907591.html
- https://github.com/myh0st/scripts/blob/master/seeyon-officeservlet-fileread.py
