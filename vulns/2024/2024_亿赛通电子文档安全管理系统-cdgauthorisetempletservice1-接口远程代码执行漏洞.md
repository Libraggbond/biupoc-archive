---
title: 亿赛通电子文档安全管理系统 CDGAuthoriseTempletService1 接口远程代码执行漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2024-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b851gwBq1ru_r-apRLOdXmqMGNRM6ibmNGLc2JCcBYsgJyc1fVhbIsUeav9OGb-QhW8E2pNa9OjFw6-fuCH_apm5jF2eMp6uMe4aLp_j_ZaQR52buQoREprgw8EX3OrS3JzbkmZYcpab6RXNW2NJ8w5YCB4A3ubT99XFhQE
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdocRenewApp%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://y4tacker.github.io/2023/12/13/year/2023/12/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E6%B5%85%E6%9E%90/
- https://stack.chaitin.com/vuldb/detail/49323d29-68eb-4fe9-ba5a-b8eb13345de0
- https://www.cnblogs.com/fuchangjiang/p/17718553.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FCDGAuthoriseTempletService1%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19611).md
- https://x.threatbook.com/v5/article?threatInfoID=98700
- https://www.ddpoc.com/DVB-2024-5852.html
- https://blog.csdn.net/2401_84904969/article/details/138756246
- https://gitea.com/Run0nceEx/POC
- https://www.esafenet.com/
- https://bbs.decoyit.com/thread-773-1-1.html
- https://peiqif4ck.github.io/codeaudit/2023/09/articles/2d6e04e436b4b308/
- https://www.cnblogs.com/fuchangjiang/p/17718515.html
- https://cn-sec.com/archives/2504724.html
- https://security.zone.ci/vulns/msec/307817.html
- https://github.com/zan8in/pocwiki/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://gobysec.net/goExp
- https://ti.qianxin.com/vulnerability/notice-list
- https://0xf4n9x.github.io/cdg-xstream-deserialization-arbitrary-file-upload.html
- https://stack.chaitin.com/vuldb/detail/3dfa0e31-2b8f-4f50-941f-c8a68fc96493
- https://www.cnblogs.com/fuchangjiang/p/17718497.html
- https://ddpoc.com/
- https://www.secevery.com/toBugInfo?id=1759781539190845441
- https://cn-sec.com/archives/3064948.html
- https://starmap.dbappsecurity.com.cn/info/6774
- https://zhuanlan.zhihu.com/p/651945065
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
- https://blog.csdn.net/weixin_48539059/category_12739731.html
- https://get-shell.com/3601.html
---

# 亿赛通电子文档安全管理系统 CDGAuthoriseTempletService1 接口远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b851gwBq1ru_r-apRLOdXmqMGNRM6ibmNGLc2JCcBYsgJyc1fVhbIsUeav9OGb-QhW8E2pNa9OjFw6-fuCH_apm5jF2eMp6uMe4aLp_j_ZaQR52buQoREprgw8EX3OrS3JzbkmZYcpab6RXNW2NJ8w5YCB4A3ubT99XFhQE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-03-07
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统的CDGAuthoriseTempletService1接口存在远程代码执行漏洞，可导致服务器沦陷

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdocRenewApp%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://y4tacker.github.io/2023/12/13/year/2023/12/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E6%B5%85%E6%9E%90/
- https://stack.chaitin.com/vuldb/detail/49323d29-68eb-4fe9-ba5a-b8eb13345de0
- https://www.cnblogs.com/fuchangjiang/p/17718553.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FCDGAuthoriseTempletService1%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-19611).md
- https://x.threatbook.com/v5/article?threatInfoID=98700
- https://www.ddpoc.com/DVB-2024-5852.html
- https://blog.csdn.net/2401_84904969/article/details/138756246
- https://gitea.com/Run0nceEx/POC
- https://www.esafenet.com/
- https://bbs.decoyit.com/thread-773-1-1.html
- https://peiqif4ck.github.io/codeaudit/2023/09/articles/2d6e04e436b4b308/
- https://www.cnblogs.com/fuchangjiang/p/17718515.html
- https://cn-sec.com/archives/2504724.html
- https://security.zone.ci/vulns/msec/307817.html
- https://github.com/zan8in/pocwiki/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://gobysec.net/goExp
- https://ti.qianxin.com/vulnerability/notice-list
- https://0xf4n9x.github.io/cdg-xstream-deserialization-arbitrary-file-upload.html
- https://stack.chaitin.com/vuldb/detail/3dfa0e31-2b8f-4f50-941f-c8a68fc96493
- https://www.cnblogs.com/fuchangjiang/p/17718497.html
- https://ddpoc.com/
- https://www.secevery.com/toBugInfo?id=1759781539190845441
- https://cn-sec.com/archives/3064948.html
- https://starmap.dbappsecurity.com.cn/info/6774
- https://zhuanlan.zhihu.com/p/651945065
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
- https://blog.csdn.net/weixin_48539059/category_12739731.html
- https://get-shell.com/3601.html
