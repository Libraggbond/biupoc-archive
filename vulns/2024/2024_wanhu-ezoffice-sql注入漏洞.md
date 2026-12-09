---
title: Wanhu ezOFFICE SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 万户
product: Wanhu ezOFFICE
published: '2024-02-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-GUeFi2du0j9WZD0zDY69Uzj1WFx-0iwxkdNrtVujn9IDMcwE2OkbUomPs2Eu_trPbKnenDLFw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E5%8D%8F%E5%90%8C%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0receivefile_gd.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443508
- https://blog.csdn.net/jd_cx/article/details/148089293
- https://mrxn.net/jswz/defaultroot-ezOFFICE-getNextAutoCode-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezoffice%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0SignatureEditFrm%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://starmap.dbappsecurity.com.cn/info/7049
- https://ddpoc.com/DVB-2024-7947.html
- https://www.yingjikeji.cn/sys-nd/633.html
- https://avd.aliyun.com/detail?id=AVD-2024-1012
- https://cn-sec.com/archives/4033964.html
- https://www.sentinelone.com/vulnerability-database/cve-2024-1012/
- https://www.cve.org/CVERecord?id=CVE-2024-1012
- https://nvd.nist.gov/vuln/detail/CVE-2024-1012
- https://vuldb.com/vuln/252281
---

# Wanhu ezOFFICE SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-GUeFi2du0j9WZD0zDY69Uzj1WFx-0iwxkdNrtVujn9IDMcwE2OkbUomPs2Eu_trPbKnenDLFw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：Wanhu ezOFFICE
- **收录日期**：2024-02-01
- **PoC 状态**：Not yet public

## 描述

Wanhu ezOFFICE是中国万户（Wanhu）公司的一款全面的办公套件软件。 Wanhu ezOFFICE 11.1.0版本存在SQL注入漏洞，该漏洞源于defaultroot/platform/bpm/work_flow/operate/wf_printnum.jsp 中包含一些未知处理，通过参数 recordId导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E5%8D%8F%E5%90%8C%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0receivefile_gd.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443508
- https://blog.csdn.net/jd_cx/article/details/148089293
- https://mrxn.net/jswz/defaultroot-ezOFFICE-getNextAutoCode-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezoffice%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0SignatureEditFrm%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://starmap.dbappsecurity.com.cn/info/7049
- https://ddpoc.com/DVB-2024-7947.html
- https://www.yingjikeji.cn/sys-nd/633.html
- https://avd.aliyun.com/detail?id=AVD-2024-1012
- https://cn-sec.com/archives/4033964.html
- https://www.sentinelone.com/vulnerability-database/cve-2024-1012/
- https://www.cve.org/CVERecord?id=CVE-2024-1012
- https://nvd.nist.gov/vuln/detail/CVE-2024-1012
- https://vuldb.com/vuln/252281
