---
title: 信呼OA index.php openkqjAction SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: ''
product: 信呼OA
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fdvpZhOHr_bOcLDKIzCxWOwI59mvXJq63S2j-cVm15lh0Na5FvTRgeAtKfAArU5uKR03prhXBKeOzcNBVJ1KhsdleoGQVz7VLeK0EQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BF%A1%E5%91%BCOA/%E4%BF%A1%E5%91%BCOA%E5%8A%9E%E5%85%AC%E7%B3%BB%E7%BB%9F%E5%89%8D%E5%8F%B0index.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BF%A1%E5%91%BCOA/%E4%BF%A1%E5%91%BCOA%E7%B3%BB%E7%BB%9Findex%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/Libao657/article/details/143175175
- https://wiki.shikangsi.com/post/share/789dad54-851b-4ec6-a1f6-11271e30db71
- https://cn-sec.com/archives/2903272.html
- https://www.secevery.com/toBugInfo?id=1909184238278459393
- https://cn-sec.com/archives/4610471.html
- https://cloud.tencent.com/developer/article/2651910
---

# 信呼OA index.php openkqjAction SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fdvpZhOHr_bOcLDKIzCxWOwI59mvXJq63S2j-cVm15lh0Na5FvTRgeAtKfAArU5uKR03prhXBKeOzcNBVJ1KhsdleoGQVz7VLeK0EQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：信呼OA
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

信呼OA openkqjAction 存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BF%A1%E5%91%BCOA/%E4%BF%A1%E5%91%BCOA%E5%8A%9E%E5%85%AC%E7%B3%BB%E7%BB%9F%E5%89%8D%E5%8F%B0index.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BF%A1%E5%91%BCOA/%E4%BF%A1%E5%91%BCOA%E7%B3%BB%E7%BB%9Findex%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/Libao657/article/details/143175175
- https://wiki.shikangsi.com/post/share/789dad54-851b-4ec6-a1f6-11271e30db71
- https://cn-sec.com/archives/2903272.html
- https://www.secevery.com/toBugInfo?id=1909184238278459393
- https://cn-sec.com/archives/4610471.html
- https://cloud.tencent.com/developer/article/2651910
