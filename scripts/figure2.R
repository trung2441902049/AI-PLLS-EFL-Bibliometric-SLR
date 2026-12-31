# Figure 2, keyword degree against the fixed-margin null model. Base R only.
# Usage, from the repository folder, after null_model.py: Rscript scripts/figure2.R
x <- read.csv("bibliometrics/keyword_incidence.csv")
labels <- read.csv("bibliometrics/keyword_labels.csv")
x$term <- ifelse(labels$term[match(x$term_code, labels$term_code)] == "", x$term_code, labels$term[match(x$term_code, labels$term_code)])
y <- read.csv("outputs/null_model_python.csv")
d <- subset(y,metric=="degree")
t <- table(x$record_code,x$term)
m <- t[,colSums(t)>=5]
z <- crossprod(m)
diag(z)<-0
stopifnot(nrow(t)==218,ncol(t)==703,max(t)==1,nrow(d)==26,all(d$n_networks==5000),
          sum(z>0)==228,sum(z>=2)==84,all(rowSums(z>0)[d$term]==d$observed),
          all(colSums(m)[d$term]==d$records))
d<-d[order(-d$observed,-d$records,d$term),]
lab<-d$term
substr(lab,1,1)<-toupper(substr(lab,1,1))
for (k in c('ai','efl','l2','chatgpt')) lab<-gsub(paste0('\\b',k,'\\b'),if(k=="chatgpt") "ChatGPT" else toupper(k),lab,ignore.case=TRUE)
plotFig<-function(){
par(mar=rep(0,4),family="Helvetica",xaxs="i",yaxs="i",lend="round")
plot.new(); plot.window(xlim=c(-32,32),ylim=c(-1,29))
n<-26:1
ink<-"#142F42"; teal<-"#00685E"; grey<-"#4B6273"
for(i in n[n%%2==0])rect(-32,i-.5,32,i+.5,col="#F1F5F7",border=NA)
for(j in seq(0,25,5))segments(j,.5,j,26.5,col="#CBD7DB",lwd=.75)
text(seq(0,25,5),.02,seq(0,25,5),cex=.84,col=grey)
text(-31.7,27.35,"Author keyword",adj=0,font=2,col=ink,cex=.92)
text(-4.8,27.35,"Papers",font=2,col=ink,cex=.92)
text(12.5,27.35,"Distinct neighbours",font=2,col=ink,cex=.92)
text(29,27.35,"Degree",font=2,col=ink,cex=.92)
segments(-32,26.65,32,26.65,col=ink,lwd=1.3)
focus<-lab%in%c("Self-regulated learning","L2 writing")
for (i in 1:26){
 a<-if(focus[i]) teal else ink
 text(-31.65,n[i],lab[i],adj=0,font=if(focus[i]) 2 else 1,col=a,cex=.87)
 text(-4.8,n[i],d$records[i],col=ink,cex=.87)
 segments(d$null_2.5[i],n[i],d$null_97.5[i],n[i],lwd=3.4,col="#95AEBE")
 points(d$observed[i],n[i],pch=if(focus[i])18 else 16,col=a,cex=if(focus[i])1.32 else .9)
 text(29,n[i],d$observed[i],font=2,col=a,cex=.87)
}
}
png("outputs/figure2_keyword_degree.png",width=7.65,height=7.15,units="in",res=400,pointsize=12,bg="white");plotFig();dev.off()
