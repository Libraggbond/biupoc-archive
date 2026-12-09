---
title: 北京金和网络股份有限公司金和OA系统存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和OA系统
published: '2026-02-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v_K12uCxEitTQt9l0mXIJHS8VxGXd7J0WNMcTpJ_lR0y17CVc_Udq1XdfylxPE0ClrRxQ7jz8-4nRYlKljiDuZBUKGg6pbQm_q1TCl-CnaBFBd565zdk8POXT_IYEDgRX7k
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E5%8D%8F%E5%90%8C%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0DBModules.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/sugxvxuysv/article/details/135852739
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3IncentivePlanFulfillAppprove.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-57331
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3SignUpload.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/0neOr2eR0/p/18733376
- https://blog.csdn.net/weixin_69010236/article/details/135852223
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-095445
- https://cn-sec.com/archives/3776416.html
- https://starmap.dbappsecurity.com.cn/info/6975
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-16427
- https://avd.aliyun.com/detail?id=AVD-2024-11060
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6-GeneralXmlhttpPage.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2508245.html
- https://zone.ci/aliyun/ali_nonvd/267126.html
- https://cn-sec.com/archives/3107595.html
- https://github.com/wudijun/jhOA_sqli
---

# 北京金和网络股份有限公司金和OA系统存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v_K12uCxEitTQt9l0mXIJHS8VxGXd7J0WNMcTpJ_lR0y17CVc_Udq1XdfylxPE0ClrRxQ7jz8-4nRYlKljiDuZBUKGg6pbQm_q1TCl-CnaBFBd565zdk8POXT_IYEDgRX7k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和OA系统
- **收录日期**：2026-02-13
- **PoC 状态**：Not yet public

## 描述

北京金和网络股份有限公司金和OA系统存在SQL注入漏洞,攻击者可通过该漏洞读取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E5%8D%8F%E5%90%8C%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0DBModules.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/sugxvxuysv/article/details/135852739
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3IncentivePlanFulfillAppprove.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-57331
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3SignUpload.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/0neOr2eR0/p/18733376
- https://blog.csdn.net/weixin_69010236/article/details/135852223
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-095445
- https://cn-sec.com/archives/3776416.html
- https://starmap.dbappsecurity.com.cn/info/6975
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-16427
- https://avd.aliyun.com/detail?id=AVD-2024-11060
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6-GeneralXmlhttpPage.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2508245.html
- https://zone.ci/aliyun/ali_nonvd/267126.html
- https://cn-sec.com/archives/3107595.html
- https://github.com/wudijun/jhOA_sqli
