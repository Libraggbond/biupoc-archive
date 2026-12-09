---
title: Yonyou YonBIP MA 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: 用友
product: Yonyou YonBIP
published: '2025-04-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sAG-hpeZXHE4U52Ac37Yv3s0X57yODt6uCrfGA5pasiAYwtIwtZ6eAfU-64ZvSOOohhk5ChI9Z75Yu1g
references:
- https://cve.imfht.com/detail/CVE-2025-3562?lang=en
- https://vulnerability.circl.lu/vuln/cnvd-2025-12806
- https://wiki.shikangsi.com/post/share/7329f367-dd6e-48fb-b585-e10fbfc63bb2
- https://s4e.io/tools/yonyou-yonbip-path-traversal-cve-2025-66744
- https://app.opencve.io/cve/?product=yonbip&vendor=yonyou
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BYonBIP%E9%AB%98%E7%BA%A7%E7%89%88yonbiplogin%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/IDHALASHAO/article/details/143888750
- https://github.com/novysodope/fupo_for_yonyou
---

# Yonyou YonBIP MA 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sAG-hpeZXHE4U52Ac37Yv3s0X57yODt6uCrfGA5pasiAYwtIwtZ6eAfU-64ZvSOOohhk5ChI9Z75Yu1g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Yonyou YonBIP
- **收录日期**：2025-04-17
- **PoC 状态**：Not yet public

## 描述

Yonyou YonBIP MA是中国用友（Yonyou）公司的一个商业创新平台。 Yonyou YonBIP MA 2.7版本存在路径遍历漏洞，该漏洞源于文件/mobsm/common/userfile中参数path操作不当，可能导致路径遍历攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-3562?lang=en
- https://vulnerability.circl.lu/vuln/cnvd-2025-12806
- https://wiki.shikangsi.com/post/share/7329f367-dd6e-48fb-b585-e10fbfc63bb2
- https://s4e.io/tools/yonyou-yonbip-path-traversal-cve-2025-66744
- https://app.opencve.io/cve/?product=yonbip&vendor=yonyou
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BYonBIP%E9%AB%98%E7%BA%A7%E7%89%88yonbiplogin%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/IDHALASHAO/article/details/143888750
- https://github.com/novysodope/fupo_for_yonyou
