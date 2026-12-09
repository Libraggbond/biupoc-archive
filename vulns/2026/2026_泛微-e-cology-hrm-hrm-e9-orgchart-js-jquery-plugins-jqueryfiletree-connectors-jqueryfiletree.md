---
title: 泛微 E-Cology /hrm/hrm_e9/orgChart/js/jquery/plugins/jqueryFileTree/connectors/jqueryFileTree.jsp 目录遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: 泛微
product: 泛微E-Cology
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_LuRU_YcIUubYw8krSxBYwNKMvnLIjFbylMDICLIbpFHzSD7eForjPy4A9nuuXn3QBzCDqg3XqMsG-F-bB085z1gXSMmHMl_pjAfGdjymJy5nxax-SbaCWsVtTvv1v-1v3mcaoguSg1fo0Pi_nFyQyAvAywpGaUqJg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology-JqueryFileTree.jsp%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Cology%20jqueryFileTree.jsp%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Cology-jqueryFileTree.jsp-%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-92362
- https://stack.chaitin.com/poc/detail/844
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology-JqueryFileTree.jsp%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
---

# 泛微 E-Cology /hrm/hrm_e9/orgChart/js/jquery/plugins/jqueryFileTree/connectors/jqueryFileTree.jsp 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_LuRU_YcIUubYw8krSxBYwNKMvnLIjFbylMDICLIbpFHzSD7eForjPy4A9nuuXn3QBzCDqg3XqMsG-F-bB085z1gXSMmHMl_pjAfGdjymJy5nxax-SbaCWsVtTvv1v-1v3mcaoguSg1fo0Pi_nFyQyAvAywpGaUqJg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：泛微E-Cology
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

泛微e-cology是由上海泛微网络科技股份有限公司开发的企业协同办公管理平台，广泛应用于各类企事业单位和政府机构。该产品涵盖人力资源管理、流程审批、文档管理、项目管理、知识管理等核心业务模块，支持多组织、多语言、多时区的复杂业务场景，是中国领先的OA协同办公解决方案之一。泛微e-cology /hrm/hrm_e9/orgChart/js/jquery/plugins/jqueryFileTree/connectors/jqueryFileTree.jsp 接口存在目录遍历漏洞，攻击者可遍历服务器目录结构，获取敏感文件信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology-JqueryFileTree.jsp%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Cology%20jqueryFileTree.jsp%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Cology-jqueryFileTree.jsp-%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-92362
- https://stack.chaitin.com/poc/detail/844
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA-E-Cology-JqueryFileTree.jsp%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E6%BC%8F%E6%B4%9E.md
