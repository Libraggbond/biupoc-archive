---
title: 泛微e-office /general/weibo/javascript/uploadify/uploadify.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,AI,两高一弱
vendor: 泛微
product: 泛微eoffice
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QSuQ5O29ZbwuX-820e4rG9C8avEzyp_0WL-LH72ABwurp067ABwl5mb0fMDHF9DZ5zZcUNMcof5JXD3YfheU2JU_S_fLfuTDrezKbcqVM_1qhiO7tFQvGPFFu1Lq0ZUWGlnrILw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-office-uploadify.php%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0125592
- https://www.cnblogs.com/pursue-security/p/17677400.html
- https://www.sbr-info.com/fuwu/ld/641.html
- https://blog.csdn.net/qq_41904294/article/details/130832416
- https://www.cnblogs.com/1zzZ/p/17751575.html
- https://xhnic.cumt.edu.cn/f1/f3/c20548a651763/page.htm
- https://github.com/J1ezds/Vulnerability-Wiki-page/blob/main/oa/%E6%B3%9B%E5%BE%AEOA-E-Office-uploadify-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2023-2648
- https://download.sangfor.com.cn/a88354b04cff4ea09df46f60dae4592f.pdf
---

# 泛微e-office /general/weibo/javascript/uploadify/uploadify.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QSuQ5O29ZbwuX-820e4rG9C8avEzyp_0WL-LH72ABwurp067ABwl5mb0fMDHF9DZ5zZcUNMcof5JXD3YfheU2JU_S_fLfuTDrezKbcqVM_1qhiO7tFQvGPFFu1Lq0ZUWGlnrILw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,AI,两高一弱
- **影响产品**：泛微eoffice
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

泛微E-Office是一款标准化的协同OA办公软件，旨在为企业提供移动化、无纸化、数字化的办公平台。该漏洞存在于文件上传功能中，攻击者可以通过上传特制的PHP文件，执行恶意代码，从而实现远程代码执行，可能导致敏感信息泄露、数据篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-office-uploadify.php%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0125592
- https://www.cnblogs.com/pursue-security/p/17677400.html
- https://www.sbr-info.com/fuwu/ld/641.html
- https://blog.csdn.net/qq_41904294/article/details/130832416
- https://www.cnblogs.com/1zzZ/p/17751575.html
- https://xhnic.cumt.edu.cn/f1/f3/c20548a651763/page.htm
- https://github.com/J1ezds/Vulnerability-Wiki-page/blob/main/oa/%E6%B3%9B%E5%BE%AEOA-E-Office-uploadify-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2023-2648
- https://download.sangfor.com.cn/a88354b04cff4ea09df46f60dae4592f.pdf
