---
title: 金蝶OA /comm_user.jsp 路径存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金蝶
product: 金蝶OA
published: '2023-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ehYBs7Mgcv31YVjeOWN8ERBo9Kf7RoHuQuGyg4DQ07pNeKBL7jdxfn-UqhOJfeYPotelIRNd_E473vRkon0wt0CrVj34YnMH12QjbgLb
references:
- https://www.ddpoc.com/DVB-2021-1202.html
- https://qkl.seebug.org/vuldb/ssvid-90768
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0133721
- https://qkl.seebug.org/appdir/Kingdee
- https://github.com/DSO-Lab/pocscan
- https://stack.chaitin.com/techblog/detail/180
- https://download.xray.cool/vul/453vul.pdf
---

# 金蝶OA /comm_user.jsp 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ehYBs7Mgcv31YVjeOWN8ERBo9Kf7RoHuQuGyg4DQ07pNeKBL7jdxfn-UqhOJfeYPotelIRNd_E473vRkon0wt0CrVj34YnMH12QjbgLb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金蝶OA
- **收录日期**：2023-08-19
- **PoC 状态**：Not yet public

## 描述

金蝶OA系统 comm_user.jsp文件sel_type参数sql注入，可造成数据泄露，甚至服务器被入侵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1202.html
- https://qkl.seebug.org/vuldb/ssvid-90768
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0133721
- https://qkl.seebug.org/appdir/Kingdee
- https://github.com/DSO-Lab/pocscan
- https://stack.chaitin.com/techblog/detail/180
- https://download.xray.cool/vul/453vul.pdf
