---
title: 瑞友天翼应用虚拟化系统 getUserDetailByAccount SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 瑞友天翼
product: 瑞友天翼应用虚拟化系统
published: '2024-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qNKQWDitaMHPZ4iadoC98r9Ku7fxqmsz3658m4RwZNEYqv9hmnuW6I0v-DSpXs-IRf3SR38cogmevIhI3-kk2Wv0E9vWGZ6-zjTXvTN9qh9Ggask2QwASDjRKdXeQI5IiJBx
references:
- https://www.secevery.com/toBugInfo?id=1861310137472172034
- https://github.com/adminlove520/pocWiki/blob/main/%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9Fsql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/629454176
- https://www.cnblogs.com/hetianlab/p/18281128
- https://x1lys.github.io/2024/07/31/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BCRCE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/index.html
- https://rivers.chaitin.cn/blog/cq94u010lnechd2449v0
- https://www.cnvd.org.cn/patchInfo/show/651921
- https://www.xsssql.com/article/268.html
- https://www.h3c.com/cn/d_202305/1844486_30003_0.htm
- https://www.asiainfo-sec.com/security/notice/detail-6837.html
- https://0xf4n9x.github.io/realor-tianyi-multiple-sqli2rce.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9Fappsave%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2723127.html
- https://www.secrss.com/articles/53592?app=1
- https://wlaq.njupt.edu.cn/2024/0510/c14800a262238/page.htm
- https://blog.csdn.net/qq_41904294/article/details/130231497
- https://web.scut.edu.cn/2024/0626/c26042a557668/page.htm
- https://zone.huoxian.cn/d/2738
- https://www.ihonker.com/thread-32888-1-1.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9FGetPwdPolicy%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://drun1baby.top/2024/06/07/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-V7-0-5-1-%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://blog.csdn.net/m0_46699477/article/details/138814960
---

# 瑞友天翼应用虚拟化系统 getUserDetailByAccount SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qNKQWDitaMHPZ4iadoC98r9Ku7fxqmsz3658m4RwZNEYqv9hmnuW6I0v-DSpXs-IRf3SR38cogmevIhI3-kk2Wv0E9vWGZ6-zjTXvTN9qh9Ggask2QwASDjRKdXeQI5IiJBx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：瑞友天翼应用虚拟化系统
- **收录日期**：2024-11-26
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1861310137472172034
- https://github.com/adminlove520/pocWiki/blob/main/%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9Fsql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/629454176
- https://www.cnblogs.com/hetianlab/p/18281128
- https://x1lys.github.io/2024/07/31/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BCRCE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/index.html
- https://rivers.chaitin.cn/blog/cq94u010lnechd2449v0
- https://www.cnvd.org.cn/patchInfo/show/651921
- https://www.xsssql.com/article/268.html
- https://www.h3c.com/cn/d_202305/1844486_30003_0.htm
- https://www.asiainfo-sec.com/security/notice/detail-6837.html
- https://0xf4n9x.github.io/realor-tianyi-multiple-sqli2rce.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9Fappsave%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2723127.html
- https://www.secrss.com/articles/53592?app=1
- https://wlaq.njupt.edu.cn/2024/0510/c14800a262238/page.htm
- https://blog.csdn.net/qq_41904294/article/details/130231497
- https://web.scut.edu.cn/2024/0626/c26042a557668/page.htm
- https://zone.huoxian.cn/d/2738
- https://www.ihonker.com/thread-32888-1-1.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9FGetPwdPolicy%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://drun1baby.top/2024/06/07/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-V7-0-5-1-%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://blog.csdn.net/m0_46699477/article/details/138814960
