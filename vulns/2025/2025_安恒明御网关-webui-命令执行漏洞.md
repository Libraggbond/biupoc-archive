---
title: 安恒明御网关 /webui 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行
vendor: 安恒
product: 安恒明御网关
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TgNa1LaBJdeBWQuDNWh7TRcVMESVO3bIGDL2k9xixN6ckpOp1DYB3tAxApvGPhjaZFG8OX0DkdIjMQvZ91v2Huak9Bkdi9I
references:
- https://github.com/Only-MrLi/POC/blob/main/%E5%AE%89%E6%81%92%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E5%AE%89%E6%81%92-%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3-aaa_portal_auth_local_submit-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/650735787
- https://lmboke.com/archives/an-heng-ming-yu-an-quan-wang-guan-yuan-cheng-ming-ling-zhi-xing-lou-dong
- https://blog.csdn.net/m0_71285176/article/details/135504237
- https://cn-sec.com/archives/2342959.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%89%E6%81%92/%E5%AE%89%E6%81%92%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3/%E5%AE%89%E6%81%92%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3aaa_local_web_custom_auth_html_submit%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148151616
- https://github.com/ibaiw/2024Hvv/blob/main/%E5%AE%89%E6%81%92%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# 安恒明御网关 /webui 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TgNa1LaBJdeBWQuDNWh7TRcVMESVO3bIGDL2k9xixN6ckpOp1DYB3tAxApvGPhjaZFG8OX0DkdIjMQvZ91v2Huak9Bkdi9I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行
- **影响产品**：安恒明御网关
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

安恒明御网关的 aaa_local_web_custom_auth_html_submit 函数存在命令执行漏洞，攻击者可以通过构造恶意请求在目标系统上执行任意命令，可能导致敏感信息泄露、系统被完全控制等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Only-MrLi/POC/blob/main/%E5%AE%89%E6%81%92%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E5%AE%89%E6%81%92-%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3-aaa_portal_auth_local_submit-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/650735787
- https://lmboke.com/archives/an-heng-ming-yu-an-quan-wang-guan-yuan-cheng-ming-ling-zhi-xing-lou-dong
- https://blog.csdn.net/m0_71285176/article/details/135504237
- https://cn-sec.com/archives/2342959.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%89%E6%81%92/%E5%AE%89%E6%81%92%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3/%E5%AE%89%E6%81%92%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3aaa_local_web_custom_auth_html_submit%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148151616
- https://github.com/ibaiw/2024Hvv/blob/main/%E5%AE%89%E6%81%92%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
