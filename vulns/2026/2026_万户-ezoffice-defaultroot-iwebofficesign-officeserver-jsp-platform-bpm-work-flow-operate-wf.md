---
title: 万户 ezOFFICE /defaultroot/iWebOfficeSign/OfficeServer.jsp/../../platform/bpm/work_flow/operate/wf_relation.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 万户
product: 万户ezOFFICE
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a-TRdmDU22tmYz6aR4fnd_TuaL49PIvWAU-bVqAV27n-vXulaRCRTkTAjw6FdRhuWjvDoLnQSM0QfeItHyIs5P14xULBGEzuMfuvDbTR4p5yyNjFmdsxgWSgNYyKPcdePHfpYyhVSRBubDjzL-8sRr1nzS9TnffoGpqekNBrhqhVbGaaOapTCBmB70Z30OtONw
references:
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2480075.html
- https://github.com/adminlove520/pocWiki/blob/main/%E4%B8%87%E6%88%B7ezOFFICE-wf_printnum.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/defaultroot-ezOFFICE-Service-sqli.html
- https://blog.csdn.net/qq_33608000/article/details/136642212
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0SignatureEditFrm%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2465702.html
- https://mrxn.net/jswz/defaultroot-ezOFFICE-DocumentHistory-sqli.html
---

# 万户 ezOFFICE /defaultroot/iWebOfficeSign/OfficeServer.jsp/../../platform/bpm/work_flow/operate/wf_relation.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a-TRdmDU22tmYz6aR4fnd_TuaL49PIvWAU-bVqAV27n-vXulaRCRTkTAjw6FdRhuWjvDoLnQSM0QfeItHyIs5P14xULBGEzuMfuvDbTR4p5yyNjFmdsxgWSgNYyKPcdePHfpYyhVSRBubDjzL-8sRr1nzS9TnffoGpqekNBrhqhVbGaaOapTCBmB70Z30OtONw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：万户ezOFFICE
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

万户 ezOFFICE /defaultroot/iWebOfficeSign/OfficeServer.jsp/../../platform/bpm/work_flow/operate/wf_relation.jsp 接口存在 SQL 注入漏洞。该接口未对用户输入的参数进行有效过滤和转义，攻击者可构造恶意 SQL 语句注入到数据库查询中。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2480075.html
- https://github.com/adminlove520/pocWiki/blob/main/%E4%B8%87%E6%88%B7ezOFFICE-wf_printnum.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/defaultroot-ezOFFICE-Service-sqli.html
- https://blog.csdn.net/qq_33608000/article/details/136642212
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0SignatureEditFrm%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2465702.html
- https://mrxn.net/jswz/defaultroot-ezOFFICE-DocumentHistory-sqli.html
