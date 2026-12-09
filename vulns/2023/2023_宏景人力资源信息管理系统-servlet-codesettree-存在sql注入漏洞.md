---
title: 宏景人力资源信息管理系统 /servlet/codesettree 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景人力资源信息管理系统
published: '2023-05-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IB7LEnD-ijQ7Roc1oxcC1ZrNJVhE2r0Sc14W4_bsQruiZXM-Knlu58XIkY6ljJX-1-jij7qS5YjNu9AJ9wu8w1VQD5lRI_GNI3nfsNIYdAx4MKPFuvJnAm1IgqMU8axdy_dZlthXM2UZUg
references:
- https://stack.chaitin.com/vuldb/detail?id=d9dbe920-46b9-47eb-91b2-a10892a250ea
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://github.com/projectdiscovery/nuclei-templates/issues/7985
- https://gitea.com/Run0nceEx/POC/src/branch/main/%E5%AE%8F%E6%99%AFOA
- https://download.sangfor.com.cn/a2b804757c2945f4964704dffd382ef8.pdf
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%AE%8F%E6%99%AF-HCM-codesettree-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E-CNVD-2023-0874.md
- https://www.secrss.com/articles/54590
- https://itec.tsyzh.edu.cn/info/1005/1095.htm
- https://blog.csdn.net/qq_40550150/article/details/137384668
- https://www.sxxdckj.com/cms/a/bei-jing-hong-jing-shi-ji-ruan-jian-gu-fen-you-xian-gong-si-hong-jing-HCM-cun-zai-SQL-zhu-ru-lou-dong.html
- https://x.threatbook.com/v5/article?threatInfoID=54597
- https://xxb.gdufe.edu.cn/2024/0920/c4972a197757/page.htm
- https://www.ddpoc.com/DVB-2023-4321.html
- https://github.com/hanc00l/some_nuclei_templates/blob/main/HJSOFT-HCM-sql-codesettree.yaml
---

# 宏景人力资源信息管理系统 /servlet/codesettree 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IB7LEnD-ijQ7Roc1oxcC1ZrNJVhE2r0Sc14W4_bsQruiZXM-Knlu58XIkY6ljJX-1-jij7qS5YjNu9AJ9wu8w1VQD5lRI_GNI3nfsNIYdAx4MKPFuvJnAm1IgqMU8axdy_dZlthXM2UZUg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景人力资源信息管理系统
- **收录日期**：2023-05-06
- **PoC 状态**：Not yet public

## 描述

北京宏景世纪软件股份有限公司人力资源信息管理系统存在SQL注入漏洞，攻击者可利用该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail?id=d9dbe920-46b9-47eb-91b2-a10892a250ea
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://github.com/projectdiscovery/nuclei-templates/issues/7985
- https://gitea.com/Run0nceEx/POC/src/branch/main/%E5%AE%8F%E6%99%AFOA
- https://download.sangfor.com.cn/a2b804757c2945f4964704dffd382ef8.pdf
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%AE%8F%E6%99%AF-HCM-codesettree-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E-CNVD-2023-0874.md
- https://www.secrss.com/articles/54590
- https://itec.tsyzh.edu.cn/info/1005/1095.htm
- https://blog.csdn.net/qq_40550150/article/details/137384668
- https://www.sxxdckj.com/cms/a/bei-jing-hong-jing-shi-ji-ruan-jian-gu-fen-you-xian-gong-si-hong-jing-HCM-cun-zai-SQL-zhu-ru-lou-dong.html
- https://x.threatbook.com/v5/article?threatInfoID=54597
- https://xxb.gdufe.edu.cn/2024/0920/c4972a197757/page.htm
- https://www.ddpoc.com/DVB-2023-4321.html
- https://github.com/hanc00l/some_nuclei_templates/blob/main/HJSOFT-HCM-sql-codesettree.yaml
