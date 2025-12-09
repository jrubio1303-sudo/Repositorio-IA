package Tareas;

public class Nodo <T>{
	private Nodo<T> subIzq;
	private T          info;
	private Nodo<T> subDer;
	public Nodo(T dato) {
		subIzq=subDer=null;
		info=dato;
	}
	public Nodo<T> getSubIzq() {
		return subIzq;
	}
	public void setSubIzq(Nodo<T> subIzq) {
		this.subIzq = subIzq;
	}
	public T getInfo() {
		return info;
	}
	public void setInfo(T info) {
		this.info = info;
	}
	public Nodo<T> getSubDer() {
		return subDer;
	}
	public void setSubDer(Nodo<T> subDer) {
		this.subDer = subDer;
	}
}