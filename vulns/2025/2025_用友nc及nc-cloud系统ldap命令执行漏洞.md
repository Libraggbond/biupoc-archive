---
title: 用友NC及NC Cloud系统LDAP命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 用友
product: 用友NC
published: '2025-07-21 17:04:23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XWz37bnBUigtQgsqie3tPbGiEcJJMT2EO6Wi7Qaf3IQtTkf5IiC8KMkxWvB1RNje-NBG9FlFpvtC6niQCUd_r698KJWvpcCsmI8
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-C-2023-76801.md
- https://www.cnblogs.com/spmonkey/p/18013576
- https://blog.csdn.net/coodi144/article/details/129787597
- https://zhuanlan.zhihu.com/p/647100945
- https://www.cnblogs.com/spmonkey/p/17550315.html
- https://cn-sec.com/archives/2212473.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8Bnc/%E7%94%A8%E5%8F%8Bnc%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://drea1v1.github.io/2020/06/17/%E7%94%A8%E5%8F%8Bnc%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://rivers.chaitin.cn/blog/cq70jnqp1rhtmlvvdocg
- https://github.com/MzzdToT/Yongyou_NC_Cloud_upload_rce
- https://bbs.decoyit.com/thread-587-1-1.html
- https://zhuanlan.zhihu.com/p/645520783
- https://www.secrss.com/articles/20015
- https://www.gdust.edu.cn/jszx/wlaq1/xxtb/index.aspx?id=184
- https://www.cnblogs.com/pursue-security/p/17685176.html
- https://github.com/ibaiw/2023Hvv/blob/main/%E7%94%A8%E5%8F%8B%20NC%20Cloud%20jsinvoke%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
---

# 用友NC及NC Cloud系统LDAP命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XWz37bnBUigtQgsqie3tPbGiEcJJMT2EO6Wi7Qaf3IQtTkf5IiC8KMkxWvB1RNje-NBG9FlFpvtC6niQCUd_r698KJWvpcCsmI8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：用友NC
- **收录日期**：2025-07-21 17:04:23
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-C-2023-76801.md
- https://www.cnblogs.com/spmonkey/p/18013576
- https://blog.csdn.net/coodi144/article/details/129787597
- https://zhuanlan.zhihu.com/p/647100945
- https://www.cnblogs.com/spmonkey/p/17550315.html
- https://cn-sec.com/archives/2212473.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8Bnc/%E7%94%A8%E5%8F%8Bnc%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://drea1v1.github.io/2020/06/17/%E7%94%A8%E5%8F%8Bnc%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://rivers.chaitin.cn/blog/cq70jnqp1rhtmlvvdocg
- https://github.com/MzzdToT/Yongyou_NC_Cloud_upload_rce
- https://bbs.decoyit.com/thread-587-1-1.html
- https://zhuanlan.zhihu.com/p/645520783
- https://www.secrss.com/articles/20015
- https://www.gdust.edu.cn/jszx/wlaq1/xxtb/index.aspx?id=184
- https://www.cnblogs.com/pursue-security/p/17685176.html
- https://github.com/ibaiw/2023Hvv/blob/main/%E7%94%A8%E5%8F%8B%20NC%20Cloud%20jsinvoke%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
