---
title: 锐捷RG-UAC static_convert.php 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 锐捷
product: 锐捷RG-UAC
published: '2024-12-02 17:27:59'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/N31cqymsLaIEwB_YLIl4J4CKiP-kdVvQKtxCjUs_87npYvXI5wE6Nw6rLaTDc3uc_pKI0QXgfBB8pw_8dxk8hX87beIxeRWOALMONQ0L11bXwBg
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fstatic_convert.php%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1863522221710688257
- https://www.cnblogs.com/fengzun/articles/18261154
- https://blog.csdn.net/qq_36618918/article/details/136471928
- https://xxhglzx.ayit.edu.cn/info/1019/1268.htm
- https://cn-sec.com/archives/2874512.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-32517
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fstatic_convert.php%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# 锐捷RG-UAC static_convert.php 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N31cqymsLaIEwB_YLIl4J4CKiP-kdVvQKtxCjUs_87npYvXI5wE6Nw6rLaTDc3uc_pKI0QXgfBB8pw_8dxk8hX87beIxeRWOALMONQ0L11bXwBg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：锐捷RG-UAC
- **收录日期**：2024-12-02 17:27:59
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fstatic_convert.php%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1863522221710688257
- https://www.cnblogs.com/fengzun/articles/18261154
- https://blog.csdn.net/qq_36618918/article/details/136471928
- https://xxhglzx.ayit.edu.cn/info/1019/1268.htm
- https://cn-sec.com/archives/2874512.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-32517
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E4%B8%8A%E7%BD%91%E8%A1%8C%E4%B8%BA%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fstatic_convert.php%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
